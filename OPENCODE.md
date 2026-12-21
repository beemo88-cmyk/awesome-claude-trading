# Quant learning with OpenCode

This project-local integration adds six agents, six skills, ten commands, and a synthetic-only runner. It adapts the upstream course by [@RitOnchain](https://github.com/RitOnchain/awesome-claude-trading); original course and attribution retained.

## Ubuntu quick start

From the repository root, using Python 3.10+:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r code/requirements.txt
python opencode_tools/test_runner.py
python opencode_tools/run_backtests.py --list
python opencode_tools/run_backtests.py --strategy time_series_momentum
opencode
```

OpenCode must already be installed. Check `opencode --version`. Select a provider/model you have access to using the TUI; no Claude subscription is required by this integration, and no model is hardcoded. Provider costs/quotas are separate. The config uses V1-compatible fields that V2 translates (see migration docs). The course's real-data dependencies are installed for compatibility, but the runner only calls synthetic mode.

## Use the desk

Select quant-desk (the configured default) in a new session. Type:

| Command | Purpose |
|---|---|
| /learn Python basics | Beginner tutorial |
| /explain pairs trading | Strategy walkthrough |
| /quiz probability | One question at a time |
| /strategy-spec moving average crossover | Draft research rules |
| /backtest time_series_momentum | Run one synthetic test |
| /critique code/strategies/time_series_momentum.py | Independent source audit |
| /walkforward momentum | Validation plan |
| /risk-report | Simulated risk interpretation |
| /trade-journal | Draft an experiment journal |
| /data-check | Data quality audit |

For all thirteen strategies, run manually: `python opencode_tools/run_backtests.py --all`.

## Agents and skills

- quant-desk coordinates; quant-tutor teaches; quant-researcher writes specs; quant-backtester executes reviewed simulations; quant-skeptic audits; quant-risk-reviewer explains simulated risk.
- Skills: quant-learning, quant-strategy-spec, quant-honest-backtest, quant-risk-review, quant-paper-journal, quant-data-quality.
- Agents can load these skills from the project's .opencode/skills directories. Commands are project-local, not a global plugin installation.

## Limits and permissions

This is a learning environment, not an autonomous trading system. The project permission profile defaults to deny, permits course reading and quant skills, requires approval for specialist delegation and permits shell requests only from quant-backtester. Verify the effective profile with your installed OpenCode version and global settings before use. Global settings and plugins can change effective behavior; use a clean profile with no broker MCPs or credentials. Never approve arbitrary shell commands. The wrapper passes a fixed synthetic flag to allowlisted files and strips inherited credential variables, but it does not isolate the filesystem or network. It trusts reviewed repository Python code; review changes before running it. No broker or API configuration is included.

Simulation output is not evidence of profitability. This is a daily-bar teaching engine; read code/README.md for limits. The report currently includes net full, net hold-out and gross full, but not necessarily gross hold-out. The synthetic generator includes drift and mild persistence.

## Upstream and OpenCode references

- https://github.com/RitOnchain/awesome-claude-trading
- https://opencode.ai/docs/agents/
- https://opencode.ai/docs/skills/
- https://opencode.ai/docs/commands/
- https://opencode.ai/docs/migrate-v1/
- https://opencode.ai/docs/permissions/

Modifications are additive. Original LICENSE applies to upstream material.

## Validation performed for this build

- Original 13 strategy scripts retrieved from the fork and executed through the synthetic-only wrapper: 13/13 passed.
- Runner unit tests: 3/3 passed.
- Agent/skill/command frontmatter and config structurally checked.
- OpenCode CLI was not installed in the build environment. Agent discovery, model responses and permission behavior must be verified locally: start OpenCode, select quant-desk, run /learn, then /backtest time_series_momentum and confirm shell approval is requested. Do not proceed if permissions are broader than expected.

To install the overlay archive, from the root of a clean local clone run `unzip -n /path/to/awesome-claude-trading-opencode.zip -d .`. The archive adds project files only, leaving upstream README and course untouched. Check `git status --short` and inspect changes before committing.

## Current maintenance baseline

The live V1 compatibility audit subsequently registered all six agents, ten
commands and six skills; all thirteen synthetic strategies and three runner
tests passed. Use `python3 -B opencode_doctor.py --bootstrap` to repeat the
registration check. See TOOLKIT_MAINTENANCE.md for release discipline.
Actual model tool execution and desktop permissions remain untested.
