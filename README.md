# Software Documentation & Releases

[العربية](README.ar.md) · [Skill instructions](skills/document-software-release/SKILL.md) · [MIT license](LICENSE)

A reusable [Agent Skill](https://agentskills.io/specification) for writing software documentation and release material from repository evidence. Use it on a library, CLI, plugin, service or monorepo. It checks claims against the project rather than assuming a framework, support policy or release date.

## Try it

> Audit the README against the package manifest and CI. List the unsupported claims with file paths; do not edit files.

> Draft upgrade notes from the last published release to the current branch. Separate required operator actions from changes that have not shipped.

Give the agent the target repository or the relevant files. An audit produces findings; a writing request produces document edits or a draft if the agent has read-only access. Neither request authorizes publishing a release.

## Install

Copy the entire [document-software-release](skills/document-software-release) folder into the target project, **including references and assets**:

| Client | Resulting project path |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/document-software-release/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/document-software-release/SKILL.md` |

Open the target project and ask one of the questions above. Other clients that read Agent Skills can use the same folder in their documented skill location. No server, API key or build step is required to use the instructions; `agents/openai.yaml` is optional UI metadata.

**CLI option:** with Node.js and the [skills CLI](https://github.com/vercel-labs/skills), run `npx skills add . --list` from the root of this skill repository. Expect one result: `document-software-release`. Once the repository is public, run the following **from the project where you want the skill installed**. Replace `OWNER/REPO` with the published GitHub owner and repository:

```sh
npx skills add OWNER/REPO --skill document-software-release
```

To target one client explicitly, append `-a cursor`, `-a codex` or `-a claude-code`.

## Distribute

Publish the contents of this project as the repository root, retaining `skills/document-software-release/`. Do not publish a ZIP as the only file in the repository: indexers need to read the actual `SKILL.md`. Choose the channel by what it accepts:

| Channel | What to provide |
| --- | --- |
| [skills.sh](https://skills.sh/docs/faq) | Share the repository install command above. Listings are based on CLI installs, not ZIP submissions. |
| [agentskills.in](https://www.agentskills.in/) | Use **Submit a repo** to send the public GitHub URL for indexing. |
| [SkillsMP](https://skillsmp.com/about) | Make the skill folder available in a public GitHub repository. The catalog collects public skills; check the catalog separately for inclusion. |
| [Claude custom upload](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload the **skill ZIP** built below. This installs it in your account, not in a public directory. |

**Listing copy:** Software Documentation & Releases — Write and audit READMEs, deployment guides, changelogs and upgrade notes from repository evidence, in English or Arabic. Suggested topics: `agent-skills`, `software-documentation`, `release-notes`, `changelog`.

## Build the upload ZIP

From this repository root, using Python 3 (standard library only):

```sh
python tools/package_skill.py
python tools/package_skill.py --check dist/document-software-release.zip
```

The ZIP has one top-level folder, `document-software-release/`. The second command checks every filename and its contents against the source folder. The repository README, build tool and local review files stay out of the installed skill.

## Run as an MCP server (optional)

This is a second way to *read* the same files. The server has no project access or editing tools. It exposes three Markdown resources under `skill://document-software-release/`: `SKILL.md`, `references/project-documentation.md` and `references/releases-and-upgrades.md`. Clients without resource browsing can call `get_guidelines` with `document` set to `skill` (default), `project-documentation` or `releases-and-upgrades`.

**Python / stdio.** From this repository, create an environment using Python 3.12. On Windows use `py -3.12 -m venv .venv` and on Linux/macOS use `python3.12 -m venv .venv`. Activate it (`.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` in a POSIX shell), then run:

```sh
python -m pip install -r requirements.txt
python tests/smoke_mcp.py
```

Expect PASS lines for both stdio and Streamable HTTP. For a stdio client, set its command to the **absolute path** of the environment's Python and its argument to the **absolute path** of `server.py`. The client launches the process; running the script by hand with no arguments waits for protocol input.

**Docker / stdio.** Build the image on the machine that runs the MCP client:

```sh
docker build -t document-software-release:local .
```

Merge the named server entry from [mcp.json](mcp.json) into a client that uses the `mcpServers` format; keep existing entries. The config starts the image over stdin/stdout without a network, a volume mount or a published port. To exercise that exact entry, run `python tests/smoke_mcp.py --docker` from the Python environment above.

**Private remote server.** On the remote host, activate the Python environment and run the first command below. On the client machine, run the second with your SSH login. Keep both processes running and configure your HTTP MCP client with `http://127.0.0.1:18000/mcp`. Stop the tunnel and server with Ctrl+C when done.

```sh
python server.py --transport streamable-http --port 8000
ssh -N -L 127.0.0.1:18000:127.0.0.1:8000 USER@HOST
```

HTTP binds to loopback only; SSH authenticates the remote connection. This configuration does not expose an authenticated public web endpoint. See [MCP transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports).

## Optional integrations

- **Claude Code plugin:** the [manifest](.claude-plugin/plugin.json) loads the repository's standard `skills/` directory without starting a server. To try the checkout, run `claude --plugin-dir .` from this root. After publishing, run `claude plugin marketplace add OWNER/REPO` and `claude plugin install document-software-release@saddamalsalfi-release-skills`. The [marketplace file](.claude-plugin/marketplace.json) is for this repository, not an official directory listing.
- **Cursor rules:** if your project uses rules, copy [the optional rule](rules/document-software-release.mdc) to `.cursor/rules/` in the target project. The full workflow still lives in the skill; a native skill install does not require the rule.
- **Glama:** [glama.json](glama.json) identifies the maintainer for an MCP listing. It does not publish, verify or host the server.

## Prepare the GitHub repository

```sh
python tools/package_skill.py --source
python tools/package_skill.py --source --check dist/document-software-release-source.zip
```

Extract **document-software-release-source.zip** into a clean checkout of your own repository. Commit its contents at the root, **including dot-prefixed files and directories**. Inspect the diff before pushing. Do not copy the parent workspace, local environments or `dist/`. The included [GitHub Actions workflow](.github/workflows/check.yml) builds both ZIPs and tests the Python and Docker transports when Actions runs. Upload the smaller skill-only ZIP to clients instead of the source archive.
