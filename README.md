# Clover Orbit by Woods Studio

[Orbit website](https://orbit.woodsstudio.dev) · [Installation and documentation](https://orbit.woodsstudio.dev/#docs) · [Release history](https://orbit.woodsstudio.dev/#updates)

Minecraft Java 26.1.1, Fabric Loader 0.18.6+, Fabric API 0.145.4+26.1.1 and Java 25. Install one Orbit JAR at a time. The unsigned Windows preview uses Prism Launcher for the account and game startup.

## Maintaining the public feed

Edit orbit.json on main to change the site description, features, guides and changelog. For client-only updates, change version, build and jar in latest.properties. Keep launcherVersion, launcherBuild and exe pinned to the existing Windows release. The legacy release.py script assumes paired releases. Publish Clover-Orbit-VERSION.jar and the Clove-Orbit-VERSION.jar compatibility alias. The legacy Clove-Orbit-0.8.0.exe link serves the unchanged Windows 0.5.0 binary for older website templates. Both clients download from this repository and verify the file hash before saving. Protect write access to main because this repository hosts both the files and checksums.

Upload index.html to the site root. The page includes a fallback snapshot and checks GitHub on page load. Refresh the snapshot in the HTML for a new offline baseline. Invite links use a URL fragment. They do not bypass game permissions.

Independent Minecraft mod, not affiliated with Mojang or Microsoft.
