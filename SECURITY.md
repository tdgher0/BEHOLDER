# Security policy

Report security defects privately to the repository owner through GitHub private vulnerability reporting if available. Avoid posting exploit details, credentials or personal data in public issues. Support covers the current production release.

| Threat | Control and residual risk |
| --- | --- |
| Untrusted museum data | Validate records and rights, render text with React and restrict assets. Upstream facts can change. Recheck disputed items and withhold uncertain records. |
| Corrupt releases | Recompute hashes and validate before advancing verified. Hashes alone cannot authenticate a compromised publisher. Protect repository and hosting access with MFA. |
| Cross-site scripts and framing | Cloudflare response headers restrict scripts, connections and framing. Cloudflare analytics remains a trusted third party. |
| Dependency changes | Pinned actions and packages, Dependabot, npm audit, PyPI metadata and CodeQL. Review updates before merge. Security checks run separately from publication. |
| Excessive permissions | Only trusted main releases write collection commits. Browser and health checks have read access. Review workflow changes before merging. |

The Python scanner warns on [GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) for Pillow 13.0.0 when importer modules contain no ImageMath reference. This narrow source check cannot prove absence of indirect use. Review each week, upgrade to a tested fixed release when available and remove the exception.
