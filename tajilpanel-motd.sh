#!/usr/bin/env bash
# TajilPanel SSH login banner. Loaded only for interactive terminal sessions.

if [[ $- != *i* ]] || [[ ! -t 1 ]]; then
  return 0 2>/dev/null || exit 0
fi

tajilpanel_cpu_usage() {
  LC_ALL=C top -bn1 2>/dev/null | awk '
    /Cpu\(s\)|%Cpu/ {
      for (i = 1; i <= NF; i++) {
        gsub(/,/, "", $i)
        if ($i == "id") {
          idle = $(i - 1)
          if (idle ~ /^[0-9]+([.][0-9]+)?$/) {
            printf "%.2f%%", 100 - idle
            found = 1
            exit
          }
        }
      }
    }
    END { if (!found) printf "unavailable" }
  '
}

tajilpanel_ram_usage() {
  awk '
    /^MemTotal:/ { total = $2 }
    /^MemAvailable:/ { available = $2 }
    END {
      if (total > 0 && available >= 0) {
        used = total - available
        printf "%d/%dMB (%.2f%%)", used / 1024, total / 1024, used * 100 / total
      } else {
        printf "unavailable"
      }
    }
  ' /proc/meminfo
}

tajilpanel_disk_usage() {
  df -hP / 2>/dev/null | awk '
    NR == 2 { printf "%s/%s (%s)", $3, $2, $5; found = 1 }
    END { if (!found) printf "unavailable" }
  '
}

tajilpanel_load_average() {
  awk '{ printf "%s, %s, %s", $1, $2, $3 }' /proc/loadavg 2>/dev/null
}

tajilpanel_uptime() {
  uptime -p 2>/dev/null | sed 's/^up //' || printf "unavailable"
}

printf '\n'
printf '%s\n' '================================================================'
printf '%s\n' ' TajilPanel server'
printf '%s\n' ' Dashboard: https://tajil.com/'
printf '%s\n' ' Guides: https://github.com/mrsoutih-dev/tajilpanel/tree/community-free-addons/guides'
printf '%s\n' '----------------------------------------------------------------'
printf ' Current server time : %s\n' "$(date '+%Y-%m-%d %H:%M:%S %Z')"
printf ' Current load average: %s\n' "$(tajilpanel_load_average)"
printf ' Current CPU usage   : %s\n' "$(tajilpanel_cpu_usage)"
printf ' Current RAM usage   : %s\n' "$(tajilpanel_ram_usage)"
printf ' Current disk usage  : %s\n' "$(tajilpanel_disk_usage)"
printf ' System uptime       : %s\n' "$(tajilpanel_uptime)"
printf '%s\n' '================================================================'
printf '\n'
