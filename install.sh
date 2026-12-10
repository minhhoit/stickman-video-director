#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${STICKMAN_REPO_URL:-https://github.com/minhhoit/stickman-video-director.git}"
REPO_REF="${STICKMAN_REPO_REF:-main}"
PLUGIN_NAME="stickman-video-director"
SKILL_NAME="directing-stickman-videos"

TARGET="all"        # all | claude | antigravity
SCOPE="global"      # global | project
ACTION="install"    # install | uninstall
INSTALL_DEPS="false"
FROM_LOCAL=""

usage() {
  cat <<'EOF'
Stickman Video Director — Installer for Claude Code & Antigravity

Usage:
  ./install.sh [options]
  curl -fsSL https://raw.githubusercontent.com/minhhoit/stickman-video-director/main/install.sh | bash -s -- [options]

Options:
  --all                 Install for both Claude Code and Antigravity (default)
  --claude              Install for Claude Code only
  --antigravity         Install for Antigravity only
  --target <name>       Target platform: all | claude | antigravity
  --global              Install globally for your user account (default)
  --project             Install into the current project directory (.claude / .agents)
  --scope <name>        Install scope: global | project
  --ref <branch|tag>    Git branch or tag to install (default: main)
  --from-local <path>   Install from an existing local repository checkout
  --install-deps        Also run `npm install --omit=dev` for the local Code Engine runtime
  --uninstall           Remove installed plugin/skill for the selected target and scope
  -h, --help            Show this help message

Examples:
  # Install globally for both Claude Code and Antigravity
  curl -fsSL https://raw.githubusercontent.com/minhhoit/stickman-video-director/main/install.sh | bash

  # Install globally for Antigravity only
  curl -fsSL https://raw.githubusercontent.com/minhhoit/stickman-video-director/main/install.sh | bash -s -- --antigravity

  # Install into the current project for Claude Code only
  curl -fsSL https://raw.githubusercontent.com/minhhoit/stickman-video-director/main/install.sh | bash -s -- --claude --project

  # Uninstall from both Claude Code and Antigravity (global)
  curl -fsSL https://raw.githubusercontent.com/minhhoit/stickman-video-director/main/install.sh | bash -s -- --uninstall
EOF
}

log() {
  printf '[stickman-video-director] %s\n' "$*"
}

die() {
  printf '[stickman-video-director] Error: %s\n' "$*" >&2
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all)
      TARGET="all"
      shift
      ;;
    --claude)
      TARGET="claude"
      shift
      ;;
    --antigravity|--agy)
      TARGET="antigravity"
      shift
      ;;
    --target)
      [[ $# -ge 2 ]] || die "--target requires a value (all|claude|antigravity)"
      TARGET="$2"
      shift 2
      ;;
    --global)
      SCOPE="global"
      shift
      ;;
    --project|--workspace)
      SCOPE="project"
      shift
      ;;
    --scope)
      [[ $# -ge 2 ]] || die "--scope requires a value (global|project)"
      SCOPE="$2"
      shift 2
      ;;
    --ref)
      [[ $# -ge 2 ]] || die "--ref requires a branch or tag name"
      REPO_REF="$2"
      shift 2
      ;;
    --from-local)
      [[ $# -ge 2 ]] || die "--from-local requires a directory path"
      FROM_LOCAL="$2"
      shift 2
      ;;
    --install-deps)
      INSTALL_DEPS="true"
      shift
      ;;
    --uninstall)
      ACTION="uninstall"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "Unknown option: $1 (run with --help for usage)"
      ;;
  esac
done

case "$TARGET" in
  all|claude|antigravity) ;;
  *) die "Invalid target: $TARGET (expected all, claude, or antigravity)" ;;
esac

case "$SCOPE" in
  global|project) ;;
  *) die "Invalid scope: $SCOPE (expected global or project)" ;;
esac

if [[ "$SCOPE" == "global" ]]; then
  CLAUDE_SKILL_DIR="${HOME}/.claude/skills/${SKILL_NAME}"
  AGY_PLUGIN_DIR="${HOME}/.gemini/config/plugins/${PLUGIN_NAME}"
else
  CLAUDE_SKILL_DIR="${PWD}/.claude/skills/${SKILL_NAME}"
  AGY_PLUGIN_DIR="${PWD}/.agents/plugins/${PLUGIN_NAME}"
fi

if [[ "$ACTION" == "uninstall" ]]; then
  if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
    if [[ -d "$CLAUDE_SKILL_DIR" ]]; then
      rm -rf "$CLAUDE_SKILL_DIR"
      log "Removed Claude Code skill: $CLAUDE_SKILL_DIR"
    else
      log "Claude Code skill not found at $CLAUDE_SKILL_DIR (skipped)"
    fi
  fi

  if [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]]; then
    if [[ -d "$AGY_PLUGIN_DIR" ]]; then
      rm -rf "$AGY_PLUGIN_DIR"
      log "Removed Antigravity plugin: $AGY_PLUGIN_DIR"
    else
      log "Antigravity plugin not found at $AGY_PLUGIN_DIR (skipped)"
    fi
  fi
  exit 0
fi

TMP_DIR=""
cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

prepare_source() {
  if [[ -n "$FROM_LOCAL" ]]; then
    [[ -d "$FROM_LOCAL/skills/$SKILL_NAME" ]] || die "Local path does not contain skills/$SKILL_NAME: $FROM_LOCAL"
    [[ -f "$FROM_LOCAL/plugin.json" ]] || die "Local path does not contain plugin.json: $FROM_LOCAL"
    SOURCE_DIR="$FROM_LOCAL"
    log "Using local repository: $SOURCE_DIR"
    return
  fi

  command -v git >/dev/null 2>&1 || die "git is required to download ${PLUGIN_NAME}"

  TMP_DIR="$(mktemp -d)"
  SOURCE_DIR="${TMP_DIR}/repo"

  log "Fetching ${PLUGIN_NAME} (${REPO_REF}) via sparse checkout (skipping heavy README demo videos)..."
  git clone --depth 1 --branch "$REPO_REF" --filter=blob:none --sparse "$REPO_URL" "$SOURCE_DIR"
  git -C "$SOURCE_DIR" sparse-checkout set \
    --no-cone \
    '/plugin.json' \
    '/LICENSE' \
    '/README.md' \
    '/.claude-plugin/' \
    "/skills/${SKILL_NAME}/"
}

copy_dir() {
  local src="$1"
  local dst="$2"
  rm -rf "$dst"
  mkdir -p "$(dirname "$dst")"
  cp -R "$src" "$dst"
}

maybe_install_deps() {
  local skill_dir="$1"
  if [[ "$INSTALL_DEPS" == "true" && -f "$skill_dir/package.json" ]]; then
    if command -v npm >/dev/null 2>&1; then
      log "Installing Node.js runtime dependencies in $skill_dir..."
      (cd "$skill_dir" && npm install --omit=dev)
    else
      log "Warning: npm not found; skipping --install-deps in $skill_dir"
    fi
  fi
}

prepare_source

if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
  log "Installing Claude Code skill to ${CLAUDE_SKILL_DIR}..."
  copy_dir "${SOURCE_DIR}/skills/${SKILL_NAME}" "${CLAUDE_SKILL_DIR}"
  maybe_install_deps "${CLAUDE_SKILL_DIR}"
  log "Claude Code skill installed."
fi

if [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]]; then
  log "Installing Antigravity plugin to ${AGY_PLUGIN_DIR}..."
  rm -rf "${AGY_PLUGIN_DIR}"
  mkdir -p "${AGY_PLUGIN_DIR}/skills"
  cp "${SOURCE_DIR}/plugin.json" "${AGY_PLUGIN_DIR}/plugin.json"
  [[ -f "${SOURCE_DIR}/README.md" ]] && cp "${SOURCE_DIR}/README.md" "${AGY_PLUGIN_DIR}/README.md"
  [[ -f "${SOURCE_DIR}/LICENSE" ]] && cp "${SOURCE_DIR}/LICENSE" "${AGY_PLUGIN_DIR}/LICENSE"
  cp -R "${SOURCE_DIR}/skills/${SKILL_NAME}" "${AGY_PLUGIN_DIR}/skills/${SKILL_NAME}"
  maybe_install_deps "${AGY_PLUGIN_DIR}/skills/${SKILL_NAME}"
  log "Antigravity plugin installed."
fi

cat <<EOF

Done! Stickman Video Director is ready to use.

Installed locations (${SCOPE}):
EOF

if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
  printf '  - Claude Code : %s\n' "${CLAUDE_SKILL_DIR}"
fi
if [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]]; then
  printf '  - Antigravity : %s\n' "${AGY_PLUGIN_DIR}"
fi

cat <<'EOF'

Next steps:
  - In Claude Code : Start a new session and invoke `/directing-stickman-videos` or describe your stickman video idea.
                     (Or install via Claude Plugin Marketplace: `/plugin install stickman-video-director --marketplace minhhoit/stickman-video-director`)
  - In Antigravity : The `stickman-video-director` plugin loads automatically; invoke `/directing-stickman-videos` or manage it in Customizations > Installed.
EOF
