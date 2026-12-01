# BOOK_11_SCENE_STRUCTURE_VALIDATED — Closeout

Date: 2026-07-29

## Verdict

**NOT GRANTED — BLOCKED.**

The complete Book 11 candidate is mechanically reproducible, but operational admission is withheld. Cross-review adjudication records six unresolved chapter-level semantic blocker groups, and the complete workspace test suite is not green. No scene-ingredient extraction was started.

## Frozen policies

- Canonical trailing newline: exactly one `0a` byte.
- Multi-span seam: exactly `0a0a`.
- Metadata: declared chapter metadata is partition-external.
- Coverage: every nonblank prose line outside metadata has exactly one `sn`/recursive `ns`/`nar` owner. All ownership overlaps, including blank-line overlaps, are forbidden.
- `bs`: overlay only, contained by its nearest enclosing `sn`, no partition ownership.
- Derivative: exactly one frozen playtime derivative, separate from and cryptographically bound to its canonical parent.
- Migration: controlled regeneration; predecessor identities preserved.
- Validator: read-only, fail-closed, strict JSON/closed-world chapter records, and one captured byte snapshot per parsed/hashed artifact.
- Admission: mechanical PASS cannot grant admission without independent semantic PASS and green required regressions.

## Mechanical results

- Direct validator replay: PASS.
- Dedicated toxic suite: `40 passed in 1.07s`.
- Schemas: valid Draft 2020-12 JSON Schemas.
- Counts: 7 chapters, 23 partition nodes (20 `sn`, 2 recursive `ns`, 1 `nar`), 3 overlays, 1 derivative.
- Read-only replay: no Codex fixture/source mutation.
- Adversarial mechanical rereview findings were dispositioned in `mechanical-rereview-disposition.md`.

## Full workspace regression result

- Final replay: `212 passed, 3 failed` in 23.31s.
- The three failures are unrelated baseline/evidence-contract disagreements in Pass 2 and Godot gates; their implicated tracked files were byte-identical to `HEAD`.
- They remain blockers under the ticket’s full-suite acceptance condition; no out-of-scope repair was attempted.

## Independent semantic review

- PASS: Chapter 065; the Chapter 060 and Chapter 065 `bs` overlays; all metadata exclusions.
- BLOCKER: Chapter 060 requires a child `ns` for the spirit-world passage at lines 137–145.
- BLOCKER: Chapter 061 transit ownership begins at line 138, not line 142.
- BLOCKER: Chapter 062 `bs` must span lines 56–194 rather than 64–196 under the governing broad engagement/termination rule.
- BLOCKER: Chapter 063 montage classification appears to begin at line 331 rather than 370.
- BLOCKER: Chapter 064 line-207 split lacks a demonstrated leave/return or occupied-area transition.
- BLOCKER: Chapter 066 transitions must begin at lines 37, 82, 153, 175, and 232; accepted returns begin at lines 279 and 324.
- Controlling record: `semantic-review-disagreement-register.md`.

## Receipt

- Admission field: `BLOCKED`.
- Normalized receipt hash: `f5626f6352afdd8f11eed53b1f4ae8770b236b84bfa83ef4933b09c63803ba5a`.
- Receipt schema and all pinned artifact hashes replay successfully.

## Complete created/changed-file ledger

Old SHA-256 is `NONE` for files absent before this ticket. Hash-preserved inspected files are recorded separately in `migration-receipt.json`.

| Path | Old SHA-256 | New SHA-256 |
|---|---|---|
| `/mnt/data-drive/codex/ob-codex/Ob-Scene Scene Decomposition — Discovery Notes v0.6.md` | `fcc39a6303d5b3fcc070d908e3c44e14369f745e9cce7afb6b2a51adca55409d` | `2dca2cba7d8614968e0f1c58fa0b232f0bb20945ca5a0e61a9eee65ced2ff913` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter060/chapter060.manifest.json` | `f9c8b7be73dffc4190d3bf8dc037b253bc86811f48e3b34adf6c624f21f9f00c` | `150c154ce4ce767975a6596ecada2ab37bf0ac8844422dfbf9dc8f83c4f048c0` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter060/overlays/ch060-sn02-bs01.txt` | `NONE` | `a12515bc983c6349749436c8f72f0701d762b7f6916b4684aa091789d337e922` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter060/playtime/ch060-sn01.playtime.v1.txt` | `NONE` | `e033afe1634bb134083ecf9e6a0311c6c61844d0a5282abb82c10fdecaf05cef` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter061/ch061-sn01.txt` | `85150abf6c46f86eded786801bf4245b33868e4606adb72ac9e9d840be89547b` | `92f55636c873361a292ea46713f4383c67ff8a96a784217fd89603ed5e22aa95` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter061/ch061-sn02.txt` | `752ddc745807fdc7750701a9ab124412865c5a19b336b7823cbf374181b34951` | `c696b322b8aea157711279ee1286b1ad07d84b33f92ef68474696e73597ba2a2` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter061/ch061-sn03.txt` | `067063f6e1e761568e057f597ce091698849e8b84af81cf22ca9b9082a25a83b` | `f7422a97868950fb63ee1f9debf9d594ea3300b1aba8613cc9cc5e96eaec65e1` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter061/chapter061.manifest.json` | `8366a17c029b538b1a3892d6499a744660c9cc84edf397bb6fe8b7b3a321e437` | `4fac9f5a18f288dbeed161fc16643924c2e542c75cf9f816090e6de0288d233a` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter062/ch062-sn01.txt` | `fd433a2509194ee10a4ddf395421bf27cffd7d40ce92c0029bbd8b91845e3d8d` | `a35c811f396625ee2cf572aadbfb82df2f6ffc6876ee91dd1301120634c226ea` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter062/chapter062.manifest.json` | `904d2d2d23b1912ec83c521fcf80546a4f7b6b4acf023f44f3267f7234bd7315` | `6c6321ea8e9979d76d62570c03ff2da6a15de0891ac4c6164904de0260a06fde` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter062/overlays/ch062-sn01-bs01.txt` | `NONE` | `3a4596ddb8a8841fe3843742029376b40c03d9a4d4ae49c0a5cd7ec66a8c0590` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter063/ch063-nar01.txt` | `fda66aef5f2b66830d6c12c7571296d9f7b2eba60f6dc906f7bf7b3113f4c629` | `e3d7e08ebb6a70400278666ad07bbdcb0b0364d258ce3568826e68652cdb2246` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter063/ch063-sn01.txt` | `cfc99a2636715b1c1c21ab0c75562a95df2fdaf82a0b566b789c341c9c8c5cd2` | `5a24e55b9af66d14ae468a26ebbb687f88d69861b75eae86b83e43101b946d57` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter063/chapter063.manifest.json` | `ceecbff77436144689792babfc0f30e456db3114120ddded53b0a8eb2d356fe4` | `737231dd3074437cf8bf0a91e2fb64f191826f162f3e49dd796949130f230a90` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter064/ch064-sn01.txt` | `6cc03bd32b9b2032100b1f44f122993a74b74ea36aed30f1ace631482acf9f12` | `ded9032b44fd3d9e4e1a3d59cbf54728e96c6ee0b828368eb7784bb5b6e6141b` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter064/ch064-sn02.txt` | `c1c67a58e70dc85d11455853fe9572c8db796213b658564e904c7d821634ffb9` | `c6a42008decd23832336dd515980933dcb2b54119f3d437156ddc4b5e9ab3033` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter064/ch064-sn03.txt` | `4f4275257cc34e9dfbc3106ad664fd3bac4612b2b331826c431a201810a1be0c` | `84e4a49d2f331b9b59e73a511cb6eb7a6c11bfebe901e5fc64e17374fe4ab35c` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter064/ch064-sn04.txt` | `4008003e318d3627167cf91f102b8926a7414166db6bf5f8aed454005a6aedfe` | `1abcf3a7c71a693e14a9e686ea5074b81e738bfdf56136ffe6bcc174efb6a08f` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter064/chapter064.manifest.json` | `0a7558e15ef45db3c479b9b263953cd950da2e21499ceda59b67c4056f47f227` | `906b066c713275d65e25a68f519927e22dc9cfa446b00602f924e1dfdb1b89f8` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/ch065-sn01.txt` | `40a5ea4680196c684f62ad7f0347835ebc9af5457feca04e812300a74f4f9587` | `03a7badb67ec5b97ba1b26a977a44f60670847e10d787e6a7b0fb549c9a7dc46` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/ch065-sn02.txt` | `dd43057947540f56a30c0a64ff2bf8c51544a153a54eacda80ca91f637b33993` | `628b8c86ffe093ed0078fe06c794b2e17f435e49f0e3c702ee6326d352de8514` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/ch065-sn03.txt` | `92798b0d164770198ebdd5329f166d17c094af866b4d19bd8cfae3101318d71e` | `3f6b7ec01ce48462d37edb2ed078e7dc68358fbfeb6c484cd445752e4b31b6fc` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/ch065-sn04.txt` | `cbf04077d5a6b4f193770b517c51bc95355de02bff56a3597ced852d651e90fe` | `4701958c97da15aeab45854bac33233f5e0319c61a571fe6c706b4234e39330f` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/chapter065.manifest.json` | `c6817eec1cc7972676caa25c6b41fcdc2e24b48cb8f501f6b1b7f7ee9eea5aca` | `1fe2aabd70cea2c05fcf682630740fc3b423661161db032936f24e1a36bf2d32` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter065/overlays/ch065-sn04-bs01.txt` | `NONE` | `6014ebeea7edd5ee6ad5cbf60381471e02f7fd2b70745b85c3c868db078b954b` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/ch066-sn01.txt` | `ab32b9c68bc7aa3b3c647163ee79a465a25cdb2d012e3d22f67e6c29c3fddbca` | `b39370dced39c0152f2789141c782fc340fb7d617b5d7ac0b88d98b60a0f06c8` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/ch066-sn02.txt` | `fe171fb2de3185a51ec8d65952251b8926de05a96fece4a7b17be9227a88c775` | `93126578b299467179679d499a4cd14b48db9d6eb2cfc69e8311a8428c968797` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/ch066-sn03.txt` | `9c7a5ceec15a34cc5e9d7ee2098903a8e73297c8c0937053a36ecd3d10dde99f` | `c6a496f00428ef456b93d2bcab8a424c0d4b1a5681728c30533bae4b1a57f8cd` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/ch066-sn04.txt` | `eac0c35b031a54780eb2b9d5cbadf5df199852d45b3c1a51405b2d6fcd4dc1ae` | `3eb1c5929931f79d32e93b7a3eb51ecc538b08023a082428d844ecb3b27835db` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/chapter066.manifest.json` | `dbfa219646c60927813b52bc2611da9f9b2f8dabbb8eaa0506c01a16c084d20a` | `af91115036ffe4c65feadfc71bc7554f75054dd3e840afce2ec17c2fd1779f81` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/scene066-04/ch066-sn04-ns01.txt` | `d356624c919354290641d33ddea52d61f7630bf1b0d7eb06c66de5a8fb94082b` | `2bbf012b465d7b11e27955bc8b4dddc243fa8f2238e410c5647f6363c02bf352` |
| `/mnt/data-drive/codex/ob-codex/books/book_11/chapter066/scene066-04/scene066-04-ns01/ch066-sn04-ns01-ns01.txt` | `e6251877c6c7c2f10e89c91f50b6b4b8834c61e641a03c026b0450eafbb314a7` | `09fd3765b2575d5e22c50090bd6b39e38c5463f7ec4a5a7e688419fa9e1ed5a5` |
| `/mnt/data-drive/codex/ob-codex/manifests/book_11.yaml` | `c7bf2dcf35eb7376d3df8f6f51d17c96dfbd049543bc1e1ea3c352e00dde26f8` | `d07858b26c25f3077e10d1dd395f8f3f4bcb91ff44ebc4e2dbf3aafdeb85665e` |
| `/mnt/data-drive/ob-scene-workspace/contracts/book-11-scene-structure-v1/README.md` | `NONE` | `a24a9afb2c224db51243911b8ab928e47444cffce7f12aa043a866630a38d2dd` |
| `/mnt/data-drive/ob-scene-workspace/contracts/book-11-scene-structure-v1/book_11_scene_structure.v1.schema.json` | `NONE` | `75af74fc760993eda96451e8d8d3b81a39a4ac5aafa89b60ace3a765bb1547ed` |
| `/mnt/data-drive/ob-scene-workspace/contracts/book-11-scene-structure-v1/book_11_scene_structure_validation_receipt.v1.schema.json` | `NONE` | `53ece32f05ad12d5b79f70768f1a2b8248e642628dda7e4fe6ef047d679c4e8d` |
| `/mnt/data-drive/ob-scene-workspace/contracts/book-11-scene-structure-v1/migration-policy.md` | `NONE` | `7c1ed4ab5d89d23e01412891a18f3f07612cbb92f7879b7b5e756417eca81d14` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/book_11.scene-structure.validation-receipt.v1.json` | `NONE` | `f8b8a5c6ede4705c4b8552dca217a2f37a33465d5de24b33d91e2e8bf7fed6fb` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/independent-semantic-review.md` | `NONE` | `bda35562d68f35aa31895e0b6fea5a679c3152b696efc9b5b5cf119be33cd01f` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/independent-semantic-review-secondary.md` | `NONE` | `1aeb219264475ea0d489e9f45d219626487cc12dfda61e1e00809d5208eed98c` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/mechanical-rereview-disposition.md` | `NONE` | `0a96937849423f0af47570b09107e99ae041d5d208abb410da632c7965bd2b68` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/migration-receipt.json` | `NONE` | `87a479fa9d4eb473c46dd072934e6735f9bb6d48e9ff8a585173c27f41c4775e` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/pre-migration-hashes.json` | `NONE` | `dc766e680f4a1eaa50d47f5a79a9c4d6b0aa974ea3b8f34697b190e045e2fa58` |
| `/mnt/data-drive/ob-scene-workspace/evidence/book-11-scene-structure-v1/semantic-review-disagreement-register.md` | `NONE` | `4fff8b41ee94ec58e92c4743fb4155ba302f7e3f1ee73953af625b332a5103aa` |
| `/mnt/data-drive/ob-scene-workspace/gates/validate_book_11_scene_structure_v1.py` | `NONE` | `f0d41625f7e0bb639a1e3e851ca772344e6d297f06a17e0b1343d8e3ca68b43a` |
| `/mnt/data-drive/ob-scene-workspace/tests/test_book_11_scene_structure_v1.py` | `NONE` | `a19e77c23112750e489b722d72d8933605adba4424980df0e4fc3a994c366cd2` |

Changed/created files listed: 46.

The closeout file itself is excluded from its self-referential table; its final SHA-256 is reported externally after write.

## Repository preservation

- Workspace branch remained `main`; no commit, stage, push, reset, cleanup, move, or deletion was performed.
- Codex remains a separate non-Git authored/source laboratory.
- Chapter source files were not changed.
- Scene-ingredient extraction, Kenney, OSP, Godot, EngAIn, Trixel, and unrelated books were not modified.
