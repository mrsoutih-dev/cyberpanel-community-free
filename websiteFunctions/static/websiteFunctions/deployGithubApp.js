app.controller('deployGithubApp', function ($scope, $http, $timeout) {
    var domain = jQuery('#domainNamePage').text().trim();
    var pollTimer = null;
    var pollCount = 0;
    var requestConfig = {
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'Content-Type': 'application/json'
        }
    };

    $scope.repositoryUrl = '';
    $scope.branch = 'main';
    $scope.appSlug = 'my-app';
    $scope.progress = 0;
    $scope.progressMessage = '';
    $scope.deploying = false;
    $scope.deploySuccess = false;
    $scope.deployError = false;

    function fail(message) {
        $scope.deploying = false;
        $scope.deploySuccess = false;
        $scope.deployError = true;
        $scope.errorMessage = message || 'Deployment failed. Please review the repository and try again.';
        if (pollTimer) {
            $timeout.cancel(pollTimer);
            pollTimer = null;
        }
    }

    function pollStatus(statusToken) {
        pollCount += 1;
        if (pollCount > 420) {
            fail('The deployment took too long. Check the website folder before retrying.');
            return;
        }

        $http.post('/websites/deployGithubAppStatus', {
            domain: domain,
            statusToken: statusToken
        }, requestConfig).then(function (response) {
            var data = response.data || {};
            if (data.status !== 1) {
                fail(data.error_message);
                return;
            }

            $scope.progress = Number(data.progress) || 0;
            $scope.progressMessage = data.message || 'Preparing deployment.';

            if (data.state === 'success') {
                $scope.deploying = false;
                $scope.deploySuccess = true;
                $scope.deployError = false;
                $scope.appURL = data.url;
                return;
            }
            if (data.state === 'failed') {
                fail(data.error || 'GitHub could not deploy this repository.');
                return;
            }

            pollTimer = $timeout(function () {
                pollStatus(statusToken);
            }, 1500);
        }, function () {
            fail('Could not read the deployment status. Refresh the page and check the app folder.');
        });
    }

    $scope.deploy = function () {
        if ($scope.deploying) {
            return;
        }
        $scope.deploying = true;
        $scope.deploySuccess = false;
        $scope.deployError = false;
        $scope.progress = 0;
        $scope.progressMessage = 'Preparing deployment.';
        pollCount = 0;

        $http.post('/websites/deployGithubAppStart', {
            domain: domain,
            repositoryUrl: $scope.repositoryUrl,
            branch: $scope.branch,
            appSlug: $scope.appSlug
        }, requestConfig).then(function (response) {
            var data = response.data || {};
            if (data.status !== 1 || !data.statusToken) {
                fail(data.error_message || 'The deployment request could not be started.');
                return;
            }
            pollStatus(data.statusToken);
        }, function () {
            fail('Could not start deployment. Please refresh the page and retry.');
        });
    };
});
