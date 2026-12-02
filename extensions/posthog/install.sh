#!/usr/bin/env bash
# SEO-PL: PostHog extension installer.
#
# Plugin installs already ship the skill (skills/seo-pl-posthog) and the agent
# (agents/seo-pl-posthog.md), so only the MCP server is registered there. Manual
# installs (~/.claude/skills/seo-pl) also get the skill and agent copied. Data
# comes from the PostHog MCP server, so no credential is collected or stored
# here.
set -euo pipefail

main() {
    SKILL_DIR="${HOME}/.claude/skills"
    AGENTS_DIR="${HOME}/.claude/agents"

    echo "════════════════════════════════════════"
    echo "║ SEO-PL - PostHog extension      ║"
    echo "════════════════════════════════════════"

    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"

    # Support both manual (~/.claude/skills/seo-pl) and plugin installs
    # (${CLAUDE_PLUGIN_ROOT}, this checkout, or ~/.claude/plugins/cache/...).
    # A plugin install never populates ~/.claude/skills/seo-pl, so that check alone
    # would always abort; check the plugin locations too before failing.
    INSTALL_MODE=""
    PLUGIN_ROOT=""
    if [ -d "${SKILL_DIR}/seo-pl" ]; then
        INSTALL_MODE="manual"
    elif [ -n "${CLAUDE_PLUGIN_ROOT:-}" ] && [ -d "${CLAUDE_PLUGIN_ROOT}/skills/seo-pl" ]; then
        INSTALL_MODE="plugin"; PLUGIN_ROOT="${CLAUDE_PLUGIN_ROOT}"
    else
        _OWN_ROOT="$(cd "${SOURCE_DIR}/../.." >/dev/null 2>&1 && pwd || true)"
        if [ -n "${_OWN_ROOT}" ] && [ -d "${_OWN_ROOT}/skills/seo-pl" ] && [ -f "${_OWN_ROOT}/.claude-plugin/plugin.json" ]; then
            INSTALL_MODE="plugin"; PLUGIN_ROOT="${_OWN_ROOT}"
        else
            _GLOB_MATCH=$(ls -d "${HOME}/.claude/plugins/cache/"*/seo-pl/*/skills/seo-pl 2>/dev/null | tail -n1 || true)
            if [ -n "${_GLOB_MATCH}" ] && [ -d "${_GLOB_MATCH}" ]; then
                INSTALL_MODE="plugin"; PLUGIN_ROOT="$(cd "${_GLOB_MATCH}/../.." >/dev/null 2>&1 && pwd)"
            fi
        fi
    fi
    if [ -z "${INSTALL_MODE}" ]; then
        echo "✗ seo-pl base not installed (no plugin install and no ~/.claude/skills/seo-pl)."
        exit 1
    fi

    if [ "${INSTALL_MODE}" = "plugin" ]; then
        echo "✓ seo-pl plugin detected: registering the MCP server only."
        if [ ! -f "${PLUGIN_ROOT}/skills/seo-pl-posthog/SKILL.md" ] || [ ! -f "${PLUGIN_ROOT}/agents/seo-pl-posthog.md" ]; then
            echo "! This plugin version does not ship the seo-pl-posthog skill and agent yet."
            echo "  Update the seo-pl plugin, then /seo-pl posthog will load."
        fi
    fi

    if [ "${INSTALL_MODE}" = "manual" ]; then
        # Neither file carries a ${CLAUDE_PLUGIN_ROOT} launcher path, so a plain
        # copy is correct for a manual install.
        mkdir -p "${SKILL_DIR}/seo-pl-posthog"
        cp "${SOURCE_DIR}/skills/seo-pl-posthog/SKILL.md" "${SKILL_DIR}/seo-pl-posthog/SKILL.md"
        echo "✓ Installed skill: ${SKILL_DIR}/seo-pl-posthog/SKILL.md"

        mkdir -p "${AGENTS_DIR}"
        cp "${SOURCE_DIR}/agents/seo-pl-posthog.md" "${AGENTS_DIR}/seo-pl-posthog.md"
        echo "✓ Installed agent: ${AGENTS_DIR}/seo-pl-posthog.md"
    fi

    if command -v claude >/dev/null 2>&1; then
        echo
        REPLY=""
        read -rp "Register the PostHog MCP server now (https://mcp.posthog.com/mcp)? [y/N]: " REPLY || REPLY=""
        if [[ "${REPLY}" =~ ^[Yy]$ ]]; then
            if claude mcp add --transport http posthog https://mcp.posthog.com/mcp; then
                echo "✓ MCP server registered. Run /mcp in Claude Code to authenticate."
            else
                echo "! Could not register the MCP server. See extensions/posthog/docs/POSTHOG-SETUP.md"
            fi
        fi
    else
        echo
        echo "! 'claude' CLI not found. Register the MCP server manually:"
        echo "  claude mcp add --transport http posthog https://mcp.posthog.com/mcp"
    fi

    echo
    echo "Use read-only PostHog access when you authenticate (see the setup doc)."
    echo "Done. Verify inside Claude Code with: /seo-pl posthog check"
    echo "Full docs: extensions/posthog/docs/POSTHOG-SETUP.md"
}
main "$@"
