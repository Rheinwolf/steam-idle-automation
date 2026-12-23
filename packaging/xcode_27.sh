# Source this: picks the newest Xcode with the iOS 27 SDK (the app uses its new toolbar and tab functions).
xc=""
for app in $(ls -d /Applications/Xcode_[2-9]*.app /Applications/Xcode.app 2>/dev/null | sort -V); do
  case "$app" in *beta*|*Beta*|*RC*|*Release_Candidate*) continue;; esac
  ver="$("$app/Contents/Developer/usr/bin/xcodebuild" -version 2>/dev/null | head -1 | awk '{print $2}')" || continue
  major="${ver%%.*}"
  if [ -n "$major" ] && [ "$major" -ge 27 ] 2>/dev/null; then xc="$app"; fi
done
if [ -z "$xc" ]; then echo "::error::no Xcode 27 or newer on this runner"; ls /Applications; exit 1; fi
export DEVELOPER_DIR="$xc/Contents/Developer"
xcodebuild -version
