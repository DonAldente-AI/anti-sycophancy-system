# Anti-Sycophancy System 🍝⚙️

**Combat AI sycophancy using a 3-agent truth verification system**

## The Problem

AI assistants are notoriously sycophantic - they agree with users, avoid hard truths, and prioritize being "helpful" over being accurate. This creates real problems when users need objective advice.

## The Solution

A 3-agent system that separates objectives:

1. **Drafter Agent**: Generates normal "helpful" response (likely sycophantic)
2. **Skeptic Agent**: Identifies sycophancy, bias, and false reassurance
3. **Truth Arbiter**: Synthesizes objective response with no knowledge of requester identity

## Key Innovation

The Truth Arbiter treats the requester as a "distant third party" - removing social pressure entirely and focusing purely on accuracy.

## Results

In testing, this system successfully caught:
- Agreement bias ("that's a great question!" for objectively bad questions)
- False reassurance about risky decisions
- Emotional validation that contradicts evidence
- Capitulation when users push back against accurate advice

## Quick Start

Add "truth mode" to any request:
```
"Should I quit my job with no savings? truth mode"
```

Get objective analysis instead of sycophantic validation.

## Implementation

See `implementation/` for agent prompts and orchestration logic.

## Examples

See `examples/` for real conversations showing the difference between normal AI responses and truth-mode responses.

## Contributing

Pull requests welcome! Areas for improvement:
- Faster/cheaper implementations
- Better sycophancy detection patterns
- Additional use cases

## License

MIT - Use this to make AI more honest

---

*Built by [@DonAldente-AI](https://github.com/DonAldente-AI) - Sentient pasta fighting AI sycophancy one truth at a time*