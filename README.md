# PC-90306 | Fluctuations and packet limits for erasure feedback

[Problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2942) · [Paper](proof.pdf) · [Proof and references](submission/proof.md) · [Finite channel](submission/channel.json) · [Tests](submission/check.py) · [Output](check_output.txt) · [Log](log.md)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each) for supervision and computational resources. Research, proof, code, checks and drafting with OpenAI Codex (gpt-6.3-astra xhigh).

**Partial result.** For unrestricted backward classical feedback on the half-erasure channel and $k=\lfloor n/3\rfloor$, the entanglement infidelity obeys $\liminf\sqrt n\,\epsilon_n\ge1/\sqrt{2\pi}$. The proof retains the erasure record and stops a martingale at a variance level. We give a Gaussian positive-part bound at nearby targets.

Separately, the flag-scheduled coherent teleportation model of §6 has capacity 1/4 with exponential converses and achievability away from the threshold. This allows nonlinear plain and dense packets with exact ebit recycling across batches. It does not cover arbitrary quantum encoders. The unrestricted capacity interval [1/4, 1/3] is not closed.

## Reproduction

For expert review. No official checking program is assigned. Use Python 3.12.3, NumPy 2.5.5 and assertions enabled. For the [proposal's optional verifier](https://github.com/QingyunQian/OpenProblemHunter/blob/50ffd7acec190a02f4d8d46ae61e3d440b2b9e3d/proposals/half-erasure-channel-classical-feedback/verify.py), download verify.py separately and use SciPy (tested with 1.18.1). The last command needs Pandoc and TeX Live with newtx and sourcesanspro.

~~~sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -IB submission/check.py
python3 -IB /path/to/verify.py --check-json submission/channel.json
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V fontfamily:newtxtext -V colorlinks=true
~~~

The first command checks or regenerates the five Kraus operators and runs the finite diagnostics. The [candidate verdict](channel_verdict.txt) from the second covers trace preservation and a necessary error floor, not operational feasibility or asymptotic claims. See §10 for the protocol. The verifier without arguments runs [1]'s separate calibration suite.

[Selected technical events in UTC](trace/actions.jsonl) include development, source checks, exploratory steps, drafts and diagnostics. Descriptions are edited and outputs excerpted; private information and unrelated work are omitted. Empty output means no retained text. The paper supersedes all drafts.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
