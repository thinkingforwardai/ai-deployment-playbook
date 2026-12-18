# AI Deployment Playbook

Generate a staged release plan and check evidence before a pilot moves into production.

A local tool from [Thinking Forward](https://thinkingforward.ai/). Python 3.10 or later. No packages, API keys, model calls or telemetry.

## Try it

```sh
git clone https://github.com/thinkingforwardai/ai-deployment-playbook.git
cd ai-deployment-playbook
python3 tool.py --gate
```

Start with the included example and replace the owners, dates and evidence references. The command renders a Markdown runbook. Add `--gate` to return a failing exit code for incomplete or rejected evidence. A reviewer still needs to check that each reference is genuine, current and specific to the candidate.

## Example output

```text
# Illustrative dispatch assistant

Release · dispatch-v1
Owner · Operations lead

## Release evidence

- [x] Document the allowed actions and baseline. — sample/scope
- [x] Verify data rights and revocation. — sample/access
- [x] Replay routine and exception cases. — sample/replay
- [x] Compare results without affecting live decisions. — sample/shadow
- [x] Reconcile outstanding work after disabling the release. — sample/drill
- [x] Test the operator runbook with a second shift. — sample/shift
- [ ] Record approval for this exact release. — missing

## Recovery

Stop when · Any route that breaks a confirmed delivery window
Fallback · Stop showing suggestions and return pending jobs to manual dispatch.

HOLD · approval
```

## Use your own data

Copy [example.json](example.json) to a location outside this checkout. Keep identifiers anonymous. Run from the repository root.

```sh
python3 tool.py ../input.json
python3 -m unittest discover -s tests
```

Exit code 2 means invalid input. The example command returns 1 because the example deliberately has missing evidence. Omit `--gate` to print the report without failing the process.

## Resources

- [How to Deploy Enterprise AI in 2027](https://thinkingforward.ai/knowledge/enterprise-ai-deployment-2027/)
- [Service catalog and industry sources](https://thinkingforward.ai/agents/catalog.json)
- [MIT license](LICENSE)

The examples illustrate the method. Verify assumptions with the people who operate the workflow.
