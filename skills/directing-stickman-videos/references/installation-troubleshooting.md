# Manual installation and troubleshooting

## Install from the terminal

Requires Node.js/npm and Git. The installer asks which agent and installation scope to use.

Requires Node.js/npm and Git. The installer will ask which Agent to install to and the installation scope.

```sh
npx skills add kaomei/stickman-video-director --skill directing-stickman-videos
```

## Skip the README showcase videos

Use a sparse checkout to skip the README showcase videos and retrieve the Skill folder and the repository's top-level files. Run these commands from the same parent directory with Git 2.25 or newer. They also work in PowerShell.

Skip the README showcase videos via sparse checkout, checking out only the Skill folder and top-level repo files. Use Git 2.25 or newer and run the following commands in the same parent directory. PowerShell also works.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/kaomei/stickman-video-director.git stickman-video-director
git -C stickman-video-director sparse-checkout set skills/directing-stickman-videos
npx skills add ./stickman-video-director --skill directing-stickman-videos
```

You can delete the downloaded `stickman-video-director` folder if the installer copied the Skill elsewhere. Keep the folder if the installation links to files inside it.

If the installer copied the Skill to a standalone directory, you can delete the downloaded `stickman-video-director` folder. If the installation links to the files inside it, keep the folder.

## Clone timeout

If installation reports a repository clone timeout, retry with a 20-minute clone window. Run the commands in a terminal with Node.js/npm and Git available, then select the same agent and installation scope as before.

If the installer reports a repository clone timeout, extend the wait time to 20 minutes and retry. Run in a terminal with Node.js/npm and Git installed, keeping the original Agent and installation scope.

### macOS / Linux

```sh
SKILLS_CLONE_TIMEOUT_MS=1200000 npx skills add kaomei/stickman-video-director --skill directing-stickman-videos
```

### Windows PowerShell

```powershell
$env:SKILLS_CLONE_TIMEOUT_MS = "1200000"
npx skills add kaomei/stickman-video-director --skill directing-stickman-videos
```

## Local clone fallback

If the installer still times out, clone to a new local directory first, then install from that path. Run both commands from the same parent directory; this also works in PowerShell.

If the installer still times out, clone to a new local directory first and install from that path. Run these two commands in the same parent directory; PowerShell also works.

```sh
git clone --depth 1 https://github.com/kaomei/stickman-video-director.git stickman-video-director
npx skills add ./stickman-video-director --skill directing-stickman-videos
```

If `git clone` itself fails, resolve the reported network or Git error before retrying. After installation succeeds, read the installed `SKILL.md` and continue with the [first-use guide](getting-started.md).

If `git clone` itself fails, resolve the network or Git issue from the error message first and retry. After installation succeeds, read `SKILL.md` in the install directory and continue to [Getting Started](getting-started.md).
