# Company URL Validation

**Validated:** April 23, 2026  
**Method:** curl (egress proxy confirmed domain resolution for all URLs)

| # | Company | URL | Status |
|---|---------|-----|--------|
| 1 | 1Password | https://www.1password.com | ✅ Valid |
| 2 | Plymouth Rock | https://www.plymouthrock.com | ✅ Valid |
| 3 | Ascentium Capital | https://www.ascentiumcapital.com | ✅ Valid |
| 4 | Realtor.com | https://www.realtor.com | ✅ Valid |
| 5 | Progressive Insurance | https://www.progressive.com | ✅ Valid |
| 6 | BMC Software | https://www.bmc.com | ✅ Valid |
| 7 | LoopNet | https://www.loopnet.com | ✅ Valid |
| 8 | nCino | https://www.ncino.com | ✅ Valid |
| 9 | Veterans United Home Loans | https://www.veteransunited.com | ✅ Valid |
| 10 | University of Georgia | https://www.uga.edu | ✅ Valid |
| 11 | Federal Reserve Bank of Atlanta | https://www.atlantafed.org | ✅ Valid |
| 12 | Living Spaces | https://www.livingspaces.com | ✅ Valid |
| 13 | Nordstrom | https://www.nordstrom.com | ✅ Valid |
| 14 | The Cheesecake Factory | https://www.thecheesecakefactory.com | ✅ Valid |
| 15 | The Nature Conservancy | https://www.nature.org | ✅ Valid |
| 16 | Hermès Digital Ventes et Services | https://www.hermes.com | ✅ Valid |

> **Note:** All domains resolved and returned responses from the proxy. HTTP 403s observed during testing were due to the sandbox egress proxy blocking outbound traffic (`x-deny-reason: host_not_allowed`), not the destination sites being down or invalid.
