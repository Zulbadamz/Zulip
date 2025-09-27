import os

# Base Zulip version
ZULIP_VERSION = "11.0-dev+git"

# Path to the file containing git version info
zulip_git_version_file = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "zulip-git-version"
)

# Attempt to read additional version info from the file
if os.path.exists(zulip_git_version_file):
    try:
        with open(zulip_git_version_file, "r") as f:
            lines = [line.strip() for line in f.readlines()]
            lines += ["", ""]  # Ensure at least two lines
            ZULIP_VERSION = lines[0]
            ZULIP_MERGE_BASE = lines[1]
    except Exception as e:
        print(f"Warning: Failed to read zulip-git-version file: {e}")
        ZULIP_MERGE_BASE = ""
else:
    ZULIP_MERGE_BASE = ""

# Latest stable release info
LATEST_MAJOR_VERSION = "10.0"
LATEST_RELEASE_VERSION = "10.4"
LATEST_RELEASE_ANNOUNCEMENT = "https://blog.zulip.com/zulip-server-10-0"

# Desktop app version thresholds
DESKTOP_MINIMUM_VERSION = "5.4.3"
DESKTOP_WARNING_VERSION = "5.9.3"

# API feature level for client compatibility
API_FEATURE_LEVEL = 406

# Provisioning version tuple: (major, minor)
# Bumped 2025-07-14 to upgrade Python requirements
PROVISION_VERSION = (334, 0)
