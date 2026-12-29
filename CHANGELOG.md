# Changelog

# [5.27.0](https://github.com/bcgov/cas-registration/compare/v5.26.0...v5.27.0) (2026-12-29)

### Bug Fixes

- align inline fields with long units ([#5622](https://github.com/bcgov/cas-registration/issues/5622)) ([4fa6117](https://github.com/bcgov/cas-registration/commit/4fa6117e2145fbf1a40bc884c1b34dca1922ed5d))
- align reporting year operator lookup with report RLS ([#5588](https://github.com/bcgov/cas-registration/issues/5588)) ([1e6de7c](https://github.com/bcgov/cas-registration/commit/1e6de7c4b214db748da379e286ee7b44b95ba0f4))
- delete empty past-year report when its draft version is deleted ([#5628](https://github.com/bcgov/cas-registration/issues/5628)) ([7a75e67](https://github.com/bcgov/cas-registration/commit/7a75e670823f4d2386e65dfddcd077d31f622275))
- **deps:** update dependency django to ~6.1.4 [security] ([#5614](https://github.com/bcgov/cas-registration/issues/5614)) ([01043ed](https://github.com/bcgov/cas-registration/commit/01043edef5969afb43171b250d7aa366ea9438f3))
- grant app user permission to set database roles ([#5604](https://github.com/bcgov/cas-registration/issues/5604)) ([49f6ae8](https://github.com/bcgov/cas-registration/commit/49f6ae8ca59c3d0463c41945ab76ce23dfd8ce6c))
- hide BORO ID on final review for reporting operations ([#5623](https://github.com/bcgov/cas-registration/issues/5623)) ([6de202c](https://github.com/bcgov/cas-registration/commit/6de202c21da122fd875a52f5254dd099014c0e68))
- hide missing operation representative alert for internal users ([#5624](https://github.com/bcgov/cas-registration/issues/5624)) ([ed0cdf0](https://github.com/bcgov/cas-registration/commit/ed0cdf039824682bb37ac170ae6ece81b92f9a38))
- keep allocations in shared categories when removing an activity ([#5619](https://github.com/bcgov/cas-registration/issues/5619)) ([175dfef](https://github.com/bcgov/cas-registration/commit/175dfef19596af49d442e2d598bdc4d730ffff1f))
- keep changes without products in review changes false positive filter ([#5615](https://github.com/bcgov/cas-registration/issues/5615)) ([6e99fe9](https://github.com/bcgov/cas-registration/commit/6e99fe919b699c7c33749dadc93740fa0a0666d9))
- report validator allocation of emmission error ([#5618](https://github.com/bcgov/cas-registration/issues/5618)) ([6e4bc32](https://github.com/bcgov/cas-registration/commit/6e4bc32d0d152568fbd247bf13eabc74966354bb))
- reset obligation penalty status when paid on time ([#5621](https://github.com/bcgov/cas-registration/issues/5621)) ([4e53bfc](https://github.com/bcgov/cas-registration/commit/4e53bfcdd8c6477bd0ce607e2c65390d3591a97e))

### Features

- add solution gas fuel type ([#5608](https://github.com/bcgov/cas-registration/issues/5608)) ([4cd8f85](https://github.com/bcgov/cas-registration/commit/4cd8f85edd5a0895052d651e6436008413f1f8a6))

## [5.26.2](https://github.com/bcgov/cas-registration/compare/v5.26.0...v5.26.2) (2026-12-18)

### Bug Fixes

- grant app user permission to set database roles ([#5604](https://github.com/bcgov/cas-registration/issues/5604)) ([49f6ae8](https://github.com/bcgov/cas-registration/commit/49f6ae8ca59c3d0463c41945ab76ce23dfd8ce6c))

## [5.26.1](https://github.com/bcgov/cas-registration/compare/v5.26.0...v5.26.1) (2026-12-14)

### Bug Fixes

- grant app user permission to set database roles ([#5604](https://github.com/bcgov/cas-registration/issues/5604)) ([49f6ae8](https://github.com/bcgov/cas-registration/commit/49f6ae8ca59c3d0463c41945ab76ce23dfd8ce6c))

# [5.26.0](https://github.com/bcgov/cas-registration/compare/v5.24.0...v5.26.0) (2026-12-03)

### Bug Fixes

- 5223 emissions allocation page displays unregulated products even if the user didn't save the production page ([#5231](https://github.com/bcgov/cas-registration/issues/5231)) ([7dc849f](https://github.com/bcgov/cas-registration/commit/7dc849f54d3be2d319bf9ba0e35260006f9d8707))
- creating a report version after deleting a draft doesn't cause errors with transfers ([#5376](https://github.com/bcgov/cas-registration/issues/5376)) ([d22b8e9](https://github.com/bcgov/cas-registration/commit/d22b8e9d178da4e32afba04340da501fbcbb36a5))
- **deps:** update dependency @testing-library/jest-dom to v8 ([#5559](https://github.com/bcgov/cas-registration/issues/5559)) ([eccfbc0](https://github.com/bcgov/cas-registration/commit/eccfbc015e0ce66bcbde0c96e9f5cfce8f6e9a03))
- **deps:** update dependency deepdiff to v9 ([#5566](https://github.com/bcgov/cas-registration/issues/5566)) ([500bce1](https://github.com/bcgov/cas-registration/commit/500bce1b57bcde4df8306e570958ff29051e6f3f))
- **deps:** update dependency postcss to v8.5.33 ([#5552](https://github.com/bcgov/cas-registration/issues/5552)) ([bc91e21](https://github.com/bcgov/cas-registration/commit/bc91e21bcdeb9515ab84480747fa57639848089d))
- **deps:** update nextjs to 16.4.0 ([#5343](https://github.com/bcgov/cas-registration/issues/5343)) ([88d3e57](https://github.com/bcgov/cas-registration/commit/88d3e577c11faf21354c530eb5f272661e3f44ac))
- **deps:** update nextjs to 16.4.1 ([#5383](https://github.com/bcgov/cas-registration/issues/5383)) ([5b22b88](https://github.com/bcgov/cas-registration/commit/5b22b884091c6ab991a991d2ad333e596badcc05))
- **deps:** update nextjs to 16.4.2 ([#5396](https://github.com/bcgov/cas-registration/issues/5396)) ([c17af8e](https://github.com/bcgov/cas-registration/commit/c17af8ea102089d36108d36207936a0064676a42))
- **deps:** update nextjs to 16.4.3 ([#5438](https://github.com/bcgov/cas-registration/issues/5438)) ([d1270e8](https://github.com/bcgov/cas-registration/commit/d1270e8815b635f785c96e7e444a5ea8927188bb))
- **deps:** update nextjs to 16.4.5 ([#5482](https://github.com/bcgov/cas-registration/issues/5482)) ([57f5ad5](https://github.com/bcgov/cas-registration/commit/57f5ad50f47716f812320c3c357a68b08614a318))
- **deps:** update nextjs to 16.4.6 ([#5509](https://github.com/bcgov/cas-registration/issues/5509)) ([f666c9e](https://github.com/bcgov/cas-registration/commit/f666c9efdd28f507ebf90660635b50b1e5641897))
- **deps:** update node dependencies to 10.76.2, 6.24.0, 8.5.30 ([#5370](https://github.com/bcgov/cas-registration/issues/5370)) ([477d5b0](https://github.com/bcgov/cas-registration/commit/477d5b08849750088971072305f81e9a90c6ba8c))
- **deps:** update node dependencies to 6.22.0, 8.5.29 ([#5350](https://github.com/bcgov/cas-registration/issues/5350)) ([004fd66](https://github.com/bcgov/cas-registration/commit/004fd6660f4624698366d5c3557fcb73dd438627))
- **deps:** update node dependencies to 6.25.3, 8.5.31 ([#5424](https://github.com/bcgov/cas-registration/issues/5424)) ([6568251](https://github.com/bcgov/cas-registration/commit/6568251fc34f72c5939ca0f0221350546a22050a))
- **deps:** update node dependencies to 7.3.0, 8.5.32 ([#5446](https://github.com/bcgov/cas-registration/issues/5446)) ([626fc68](https://github.com/bcgov/cas-registration/commit/626fc68720b28958f40d33544a440e520213c8f7))
- **deps:** update tailwind to 4.3.5 ([#5488](https://github.com/bcgov/cas-registration/issues/5488)) ([2fe62a9](https://github.com/bcgov/cas-registration/commit/2fe62a94db200f98373f3013707f7e67f8e92b75))
- fetch all BCCR unit pages and add client-side DataGrid pagination ([69e3503](https://github.com/bcgov/cas-registration/commit/69e35039112f06cd69e9047b41732fef558268f9))
- filter out oneOf error just for biogenic industrial p&p ([#5480](https://github.com/bcgov/cas-registration/issues/5480)) ([7d013bf](https://github.com/bcgov/cas-registration/commit/7d013bf7e096aebcbd2aa387b67f1efa49fe116c))

### Features

- compliance calc breakdown appears on FinalReview ([#5578](https://github.com/bcgov/cas-registration/issues/5578)) ([38230de](https://github.com/bcgov/cas-registration/commit/38230ded9a8a0381392ff75070e5d65a9f333c9f))

## [5.25.3](https://github.com/bcgov/cas-registration/compare/v5.24.0...v5.25.3) (2026-11-24)

### Bug Fixes

- 5223 emissions allocation page displays unregulated products even if the user didn't save the production page ([#5231](https://github.com/bcgov/cas-registration/issues/5231)) ([7dc849f](https://github.com/bcgov/cas-registration/commit/7dc849f54d3be2d319bf9ba0e35260006f9d8707))
- creating a report version after deleting a draft doesn't cause errors with transfers ([#5376](https://github.com/bcgov/cas-registration/issues/5376)) ([d22b8e9](https://github.com/bcgov/cas-registration/commit/d22b8e9d178da4e32afba04340da501fbcbb36a5))
- **deps:** update nextjs to 16.4.0 ([#5343](https://github.com/bcgov/cas-registration/issues/5343)) ([88d3e57](https://github.com/bcgov/cas-registration/commit/88d3e577c11faf21354c530eb5f272661e3f44ac))
- **deps:** update nextjs to 16.4.1 ([#5383](https://github.com/bcgov/cas-registration/issues/5383)) ([5b22b88](https://github.com/bcgov/cas-registration/commit/5b22b884091c6ab991a991d2ad333e596badcc05))
- **deps:** update nextjs to 16.4.2 ([#5396](https://github.com/bcgov/cas-registration/issues/5396)) ([c17af8e](https://github.com/bcgov/cas-registration/commit/c17af8ea102089d36108d36207936a0064676a42))
- **deps:** update nextjs to 16.4.3 ([#5438](https://github.com/bcgov/cas-registration/issues/5438)) ([d1270e8](https://github.com/bcgov/cas-registration/commit/d1270e8815b635f785c96e7e444a5ea8927188bb))
- **deps:** update nextjs to 16.4.5 ([#5482](https://github.com/bcgov/cas-registration/issues/5482)) ([57f5ad5](https://github.com/bcgov/cas-registration/commit/57f5ad50f47716f812320c3c357a68b08614a318))
- **deps:** update nextjs to 16.4.6 ([#5509](https://github.com/bcgov/cas-registration/issues/5509)) ([f666c9e](https://github.com/bcgov/cas-registration/commit/f666c9efdd28f507ebf90660635b50b1e5641897))
- **deps:** update node dependencies to 10.76.2, 6.24.0, 8.5.30 ([#5370](https://github.com/bcgov/cas-registration/issues/5370)) ([477d5b0](https://github.com/bcgov/cas-registration/commit/477d5b08849750088971072305f81e9a90c6ba8c))
- **deps:** update node dependencies to 6.22.0, 8.5.29 ([#5350](https://github.com/bcgov/cas-registration/issues/5350)) ([004fd66](https://github.com/bcgov/cas-registration/commit/004fd6660f4624698366d5c3557fcb73dd438627))
- **deps:** update node dependencies to 6.25.3, 8.5.31 ([#5424](https://github.com/bcgov/cas-registration/issues/5424)) ([6568251](https://github.com/bcgov/cas-registration/commit/6568251fc34f72c5939ca0f0221350546a22050a))
- **deps:** update node dependencies to 7.3.0, 8.5.32 ([#5446](https://github.com/bcgov/cas-registration/issues/5446)) ([626fc68](https://github.com/bcgov/cas-registration/commit/626fc68720b28958f40d33544a440e520213c8f7))
- **deps:** update tailwind to 4.3.5 ([#5488](https://github.com/bcgov/cas-registration/issues/5488)) ([2fe62a9](https://github.com/bcgov/cas-registration/commit/2fe62a94db200f98373f3013707f7e67f8e92b75))
- fetch all BCCR unit pages and add client-side DataGrid pagination ([69e3503](https://github.com/bcgov/cas-registration/commit/69e35039112f06cd69e9047b41732fef558268f9))
- filter out oneOf error just for biogenic industrial p&p ([#5480](https://github.com/bcgov/cas-registration/issues/5480)) ([7d013bf](https://github.com/bcgov/cas-registration/commit/7d013bf7e096aebcbd2aa387b67f1efa49fe116c))

## [5.25.2](https://github.com/bcgov/cas-registration/compare/v5.24.0...v5.25.2) (2026-11-16)

### Bug Fixes

- 5223 emissions allocation page displays unregulated products even if the user didn't save the production page ([#5231](https://github.com/bcgov/cas-registration/issues/5231)) ([7dc849f](https://github.com/bcgov/cas-registration/commit/7dc849f54d3be2d319bf9ba0e35260006f9d8707))
- creating a report version after deleting a draft doesn't cause errors with transfers ([#5376](https://github.com/bcgov/cas-registration/issues/5376)) ([d22b8e9](https://github.com/bcgov/cas-registration/commit/d22b8e9d178da4e32afba04340da501fbcbb36a5))
- **deps:** update nextjs to 16.4.0 ([#5343](https://github.com/bcgov/cas-registration/issues/5343)) ([88d3e57](https://github.com/bcgov/cas-registration/commit/88d3e577c11faf21354c530eb5f272661e3f44ac))
- **deps:** update nextjs to 16.4.1 ([#5383](https://github.com/bcgov/cas-registration/issues/5383)) ([5b22b88](https://github.com/bcgov/cas-registration/commit/5b22b884091c6ab991a991d2ad333e596badcc05))
- **deps:** update nextjs to 16.4.2 ([#5396](https://github.com/bcgov/cas-registration/issues/5396)) ([c17af8e](https://github.com/bcgov/cas-registration/commit/c17af8ea102089d36108d36207936a0064676a42))
- **deps:** update nextjs to 16.4.3 ([#5438](https://github.com/bcgov/cas-registration/issues/5438)) ([d1270e8](https://github.com/bcgov/cas-registration/commit/d1270e8815b635f785c96e7e444a5ea8927188bb))
- **deps:** update node dependencies to 10.76.2, 6.24.0, 8.5.30 ([#5370](https://github.com/bcgov/cas-registration/issues/5370)) ([477d5b0](https://github.com/bcgov/cas-registration/commit/477d5b08849750088971072305f81e9a90c6ba8c))
- **deps:** update node dependencies to 6.22.0, 8.5.29 ([#5350](https://github.com/bcgov/cas-registration/issues/5350)) ([004fd66](https://github.com/bcgov/cas-registration/commit/004fd6660f4624698366d5c3557fcb73dd438627))
- **deps:** update node dependencies to 6.25.3, 8.5.31 ([#5424](https://github.com/bcgov/cas-registration/issues/5424)) ([6568251](https://github.com/bcgov/cas-registration/commit/6568251fc34f72c5939ca0f0221350546a22050a))
- **deps:** update node dependencies to 7.3.0, 8.5.32 ([#5446](https://github.com/bcgov/cas-registration/issues/5446)) ([626fc68](https://github.com/bcgov/cas-registration/commit/626fc68720b28958f40d33544a440e520213c8f7))
- filter out oneOf error just for biogenic industrial p&p ([#5480](https://github.com/bcgov/cas-registration/issues/5480)) ([7d013bf](https://github.com/bcgov/cas-registration/commit/7d013bf7e096aebcbd2aa387b67f1efa49fe116c))

## [5.25.1](https://github.com/bcgov/cas-registration/compare/v5.25.0...v5.25.1) (2026-11-06)

# [5.25.0](https://github.com/bcgov/cas-registration/compare/v5.24.1...v5.25.0) (2026-11-02)

### Bug Fixes

- copy methodology name not id when cloning reports ([#5297](https://github.com/bcgov/cas-registration/issues/5297)) ([a879594](https://github.com/bcgov/cas-registration/commit/a879594f2b9e2065074d2779e6157f8a9907724a))
- **deps:** update dependency eslint-config-next to v16.3.8 ([#5290](https://github.com/bcgov/cas-registration/issues/5290)) ([40cd430](https://github.com/bcgov/cas-registration/commit/40cd4308f8ba6b18358306a8f0e78cb11887ecb7))
- **deps:** update dependency next to v16.3.6 [security] ([#5272](https://github.com/bcgov/cas-registration/issues/5272)) ([8d27248](https://github.com/bcgov/cas-registration/commit/8d27248201b945858bc792a4c7cf3fa2d8275ae7))
- **deps:** update dependency next to v16.3.8 [security] ([78725c3](https://github.com/bcgov/cas-registration/commit/78725c30041e43241277ea89a5c53e7092718385))
- **deps:** update nextjs to 16.4.2 ([#5396](https://github.com/bcgov/cas-registration/issues/5396)) ([c17af8e](https://github.com/bcgov/cas-registration/commit/c17af8ea102089d36108d36207936a0064676a42))
- **deps:** update node dependencies to 6.25.3, 8.5.31 ([#5424](https://github.com/bcgov/cas-registration/issues/5424)) ([6568251](https://github.com/bcgov/cas-registration/commit/6568251fc34f72c5939ca0f0221350546a22050a))
- display chemical pulp help text conditionally ([#5232](https://github.com/bcgov/cas-registration/issues/5232)) ([e868f51](https://github.com/bcgov/cas-registration/commit/e868f5160a00eeecd225aac1e549575c73a1c183))
- happo shouldn't report during merge queue events ([#5315](https://github.com/bcgov/cas-registration/issues/5315)) ([2cc0458](https://github.com/bcgov/cas-registration/commit/2cc04588f68c5eed55568d5d2ea3b838aae9fb8e))
- merge queue's event name is `merge_group` ([#5271](https://github.com/bcgov/cas-registration/issues/5271)) ([6617599](https://github.com/bcgov/cas-registration/commit/66175993ecdf8838830d6be1624a870468c6df5a))
- typo ([#5305](https://github.com/bcgov/cas-registration/issues/5305)) ([e5b3436](https://github.com/bcgov/cas-registration/commit/e5b3436c0a4847183b93e7c698c48102a0a93f38))
- user can select operation representative for a supplementary report after transfer ([#5221](https://github.com/bcgov/cas-registration/issues/5221)) ([c25cef1](https://github.com/bcgov/cas-registration/commit/c25cef1c7bd9d49a42dd9136ad4ea127fd1670ff))

### Features

- bump tailwindcss to v4.3.3 ([a248555](https://github.com/bcgov/cas-registration/commit/a248555e20b4486e620d6037100b77fad51e68e3))

## [5.24.1](https://github.com/bcgov/cas-registration/compare/v5.24.0...v5.24.1) (2026-10-27)

### Bug Fixes

- 5223 emissions allocation page displays unregulated products even if the user didn't save the production page ([#5231](https://github.com/bcgov/cas-registration/issues/5231)) ([7dc849f](https://github.com/bcgov/cas-registration/commit/7dc849f54d3be2d319bf9ba0e35260006f9d8707))
- creating a report version after deleting a draft doesn't cause errors with transfers ([#5376](https://github.com/bcgov/cas-registration/issues/5376)) ([d22b8e9](https://github.com/bcgov/cas-registration/commit/d22b8e9d178da4e32afba04340da501fbcbb36a5))
- **deps:** update nextjs to 16.4.0 ([#5343](https://github.com/bcgov/cas-registration/issues/5343)) ([88d3e57](https://github.com/bcgov/cas-registration/commit/88d3e577c11faf21354c530eb5f272661e3f44ac))
- **deps:** update nextjs to 16.4.1 ([#5383](https://github.com/bcgov/cas-registration/issues/5383)) ([5b22b88](https://github.com/bcgov/cas-registration/commit/5b22b884091c6ab991a991d2ad333e596badcc05))
- **deps:** update node dependencies to 10.76.2, 6.24.0, 8.5.30 ([#5370](https://github.com/bcgov/cas-registration/issues/5370)) ([477d5b0](https://github.com/bcgov/cas-registration/commit/477d5b08849750088971072305f81e9a90c6ba8c))
- **deps:** update node dependencies to 6.22.0, 8.5.29 ([#5350](https://github.com/bcgov/cas-registration/issues/5350)) ([004fd66](https://github.com/bcgov/cas-registration/commit/004fd6660f4624698366d5c3557fcb73dd438627))

# [5.24.0](https://github.com/bcgov/cas-registration/compare/v5.23.0...v5.24.0) (2026-10-14)

# [5.23.0](https://github.com/bcgov/cas-registration/compare/v5.22.0...v5.23.0) (2026-10-13)

### Bug Fixes

- copy methodology name not id when cloning reports ([#5297](https://github.com/bcgov/cas-registration/issues/5297)) ([a879594](https://github.com/bcgov/cas-registration/commit/a879594f2b9e2065074d2779e6157f8a9907724a))
- **deps:** update dependency eslint-config-next to v16.3.8 ([#5290](https://github.com/bcgov/cas-registration/issues/5290)) ([2e1a221](https://github.com/bcgov/cas-registration/commit/2e1a2210644e441627a6ac652a924219353a6f0b))
- **deps:** update dependency next to v16.3.6 [security] ([#5272](https://github.com/bcgov/cas-registration/issues/5272)) ([8d27248](https://github.com/bcgov/cas-registration/commit/8d27248201b945858bc792a4c7cf3fa2d8275ae7))
- **deps:** update dependency next to v16.3.8 [security] ([78725c3](https://github.com/bcgov/cas-registration/commit/78725c30041e43241277ea89a5c53e7092718385))
- display chemical pulp help text conditionally ([#5232](https://github.com/bcgov/cas-registration/issues/5232)) ([e868f51](https://github.com/bcgov/cas-registration/commit/e868f5160a00eeecd225aac1e549575c73a1c183))
- happo shouldn't report during merge queue events ([#5315](https://github.com/bcgov/cas-registration/issues/5315)) ([50db38a](https://github.com/bcgov/cas-registration/commit/50db38a07ddc8b6896e9291d2791057a2cd08587))
- merge queue's event name is `merge_group` ([#5271](https://github.com/bcgov/cas-registration/issues/5271)) ([6617599](https://github.com/bcgov/cas-registration/commit/66175993ecdf8838830d6be1624a870468c6df5a))
- typo ([#5305](https://github.com/bcgov/cas-registration/issues/5305)) ([e5b3436](https://github.com/bcgov/cas-registration/commit/e5b3436c0a4847183b93e7c698c48102a0a93f38))
- user can select operation representative for a supplementary report after transfer ([#5221](https://github.com/bcgov/cas-registration/issues/5221)) ([c25cef1](https://github.com/bcgov/cas-registration/commit/c25cef1c7bd9d49a42dd9136ad4ea127fd1670ff))

### Features

- bump tailwindcss to v4.3.3 ([a248555](https://github.com/bcgov/cas-registration/commit/a248555e20b4486e620d6037100b77fad51e68e3))

# [5.22.0](https://github.com/bcgov/cas-registration/compare/v5.21.0...v5.22.0) (2026-09-22)

### Bug Fixes

- compliance summary page renders when a bccr connection error occurs ([90bdd2a](https://github.com/bcgov/cas-registration/commit/90bdd2a20ed1b9f3addecb734d5fc5e023a4e96d))
- correct validation messages for oneOf const and opted-in required errors ([dd9489c](https://github.com/bcgov/cas-registration/commit/dd9489c058220bac4d380bcd322c530c942d650c))
- **deps:** update dependency eslint-config-next to v16.3.4 ([c05358b](https://github.com/bcgov/cas-registration/commit/c05358b12400b065c308ba0d1c944323166cf70e))
- **deps:** update node dependencies ([a9a0d3a](https://github.com/bcgov/cas-registration/commit/a9a0d3a60a8ccbc97a885961852e6f6b8d280cc1))
- **deps:** update python dependencies ([3e9a1b8](https://github.com/bcgov/cas-registration/commit/3e9a1b80400e9fce0a96eb1908510c0526e1ea83))
- ensure form data synchronization during deletions in OperationRepresentativeWidget and NewOperationRepresentativeForm ([a86354c](https://github.com/bcgov/cas-registration/commit/a86354cc80b35ab49665c23262c3afceafcc9939))
- erroneous alert note on allocation of emissions page ([e203f71](https://github.com/bcgov/cas-registration/commit/e203f71c538c8263673288184fe45a03cb86eb42))
- final review page only displays production data for regulated products ([3da91ae](https://github.com/bcgov/cas-registration/commit/3da91aea840c9615c783f7e2c3cb3ca287ef1281))
- handle manual intervention for voided invoices with compliance units applied to them ([c62d724](https://github.com/bcgov/cas-registration/commit/c62d72482d0b7e23aac129a21cd15cc15bd94280))
- remove rogue info_note on Verification page ([9b17dd3](https://github.com/bcgov/cas-registration/commit/9b17dd30706f7b2c186c778a3610b4421b0ff314))
- restore saved operation type when registration purpose changes from EIO ([d755ab4](https://github.com/bcgov/cas-registration/commit/d755ab4d0515d5ca394691d7167ca7776b8ba651))
- simplify backend function & fix duplicates in return values ([cb789bb](https://github.com/bcgov/cas-registration/commit/cb789bbb1e59f20d2b22c3578015a36a4bb479fe))
- submit button is hidden from cas admin and view only ([ff1909f](https://github.com/bcgov/cas-registration/commit/ff1909f703ad0fdaaaf688fc53bfb5745a244260))
- surface a required error on every opted-in operation question ([64b3baf](https://github.com/bcgov/cas-registration/commit/64b3bafd688c6e01443090d4bcefe73aafe118db))

### Features

- penalty calculator ([cb63707](https://github.com/bcgov/cas-registration/commit/cb637075c6f86a0f3582ee606353daaff1a4d3fc))

# [5.21.0](https://github.com/bcgov/cas-registration/compare/v5.20.1...v5.21.0) (2026-09-09)

### Bug Fixes

- **deps:** update dependency eslint-config-next to v16.3.3 ([fa013f4](https://github.com/bcgov/cas-registration/commit/fa013f4df9d0175833d3f9c941570804975cb974))
- **deps:** update node dependencies ([5368034](https://github.com/bcgov/cas-registration/commit/53680343f438f9d56fff06488c3fa1a20175de66))
- has-changes conditional checking existance not value ([9eaf691](https://github.com/bcgov/cas-registration/commit/9eaf691fae7d65846ef6c9586f501cea15a0a687))
- non-approval pr_review events should not cancel in-progress CI ([ad186c2](https://github.com/bcgov/cas-registration/commit/ad186c21e321bf84e449e5cfa95400155a3283ea))

### Features

- introduce handling for capped automatic overdue penalties at 3x obligation ([0ab6fc3](https://github.com/bcgov/cas-registration/commit/0ab6fc387eb4154ac1ff0abb3e2f290c52853810))

## [5.20.1](https://github.com/bcgov/cas-registration/compare/v5.20.0...v5.20.1) (2026-09-01)

# [5.20.0](https://github.com/bcgov/cas-registration/compare/v5.19.1...v5.20.0) (2026-09-01)

### Bug Fixes

- **deps:** update dependency eslint-config-next to v16.3.2 ([4ead7d6](https://github.com/bcgov/cas-registration/commit/4ead7d68b948085a98471bda72f89f46ea7b060f))
- **deps:** update dependency next to v16.3.2 ([7e849c4](https://github.com/bcgov/cas-registration/commit/7e849c45c50a254db59b1176653226853d64387f))
- **deps:** update node dependencies ([1018f1d](https://github.com/bcgov/cas-registration/commit/1018f1d1ed87dac1339e041967eac5fdd7c73364))
- limit lime error validation message based on year and valid_from/to ([76588f2](https://github.com/bcgov/cas-registration/commit/76588f257fb676fc8cbe3d912dd1c8c9f4c600fb))

### Features

- add compliance units applied section to internal user view ([2f9862d](https://github.com/bcgov/cas-registration/commit/2f9862d34d3ee828b232e44741d98816fb466a44))
- display remote BCCR endpoint error and update endpoint to match ([f907ccf](https://github.com/bcgov/cas-registration/commit/f907ccf8f8f90faeb699aa9242c0eec53241356d))

## [5.19.1](https://github.com/bcgov/cas-registration/compare/v5.19.0...v5.19.1) (2026-08-25)

### Bug Fixes

- **deps:** update dependency eslint-config-next to v16.3.0 ([fbd3188](https://github.com/bcgov/cas-registration/commit/fbd31881b90ecf7b80356145c5892560be9bdc3b))
- **deps:** update dependency eslint-config-next to v16.3.1 ([6f5c611](https://github.com/bcgov/cas-registration/commit/6f5c611d830c30d72123dcd063e44c577492565e))
- **deps:** update node dependencies ([5f2b958](https://github.com/bcgov/cas-registration/commit/5f2b9589ae2c163a630d7fe077555e503d330393))
- file preview on registration uploads ([40987cf](https://github.com/bcgov/cas-registration/commit/40987cf5d7539917e36a3f90cebb6d22f80c3d99))
- improve button layout and add tooltip for attachment names ([e7fbb7b](https://github.com/bcgov/cas-registration/commit/e7fbb7bbbdbfdc8a93665f00748201c53230086a))
- show director's decision read-only to analysts and fix manual handling back url ([6a62810](https://github.com/bcgov/cas-registration/commit/6a62810dbe3c5bfc80c0cfc0e8393b5632e2cd09))
- Zero values get persisted on the additional reporting data form ([741715d](https://github.com/bcgov/cas-registration/commit/741715dc040a4eeb82e8dad68690aa0f7a94ca38))

# [5.19.0](https://github.com/bcgov/cas-registration/compare/v5.18.1...v5.19.0) (2026-08-12)

### Bug Fixes

- allow all authed internal users to view manual handling page ([4f970c1](https://github.com/bcgov/cas-registration/commit/4f970c11b02a0e7e41ee62855cfcde177f30f972))
- dags should have static start dates ([ed8390a](https://github.com/bcgov/cas-registration/commit/ed8390a071b75266ee8548bab816a53653730703))
- **deps:** update dependency eslint-config-next to v16.2.12 ([59864f0](https://github.com/bcgov/cas-registration/commit/59864f024d93d14316d293dae1f795425abdb574))
- **deps:** update dependency next-auth to ^5.0.0-beta.32 [security] ([9cf2bef](https://github.com/bcgov/cas-registration/commit/9cf2bef8a813d686ceff25a8d75a4e0bad310ed4))
- **deps:** update dependency postcss to v8.5.23 [security] ([cafacbc](https://github.com/bcgov/cas-registration/commit/cafacbc0dc2985ffce7283e2ce845f6ffba1c199))
- **deps:** update node dependencies ([1f08676](https://github.com/bcgov/cas-registration/commit/1f08676a613e40ac58e3838c5650c0ce56eb1853))
- display broken errors on responsible, review, and additional pages ([3951d89](https://github.com/bcgov/cas-registration/commit/3951d89ae6b57647a705db41dc00d88b11cbb2fd))
- manage obligation layout crash ([b4ac22e](https://github.com/bcgov/cas-registration/commit/b4ac22e68305a53d21a44480e10bf2a695d293f3))

### Features

- external user can see penalty amount if obligation is not yet paid ([31724a6](https://github.com/bcgov/cas-registration/commit/31724a66e3e7ae2e72004cf97d3b7f0de2047ad2))

## [5.18.1](https://github.com/bcgov/cas-registration/compare/v5.18.0...v5.18.1) (2026-07-30)

### Bug Fixes

- **deps:** update dependency next to v16.2.11 [security] ([82cc506](https://github.com/bcgov/cas-registration/commit/82cc506928cfd79c23305a06d56d877bb85f74ac))

# [5.18.0](https://github.com/bcgov/cas-registration/compare/v5.17.0...v5.18.0) (2026-07-29)

### Bug Fixes

- **deps:** update dependency postcss to v8.5.18 [security] ([44f3000](https://github.com/bcgov/cas-registration/commit/44f3000c95a6f644fbe03a4731fb836f6dd69c05))
- fix broken parent company layout and add a happo screenshot for it ([6069a06](https://github.com/bcgov/cas-registration/commit/6069a06ff16200687e1c266f9daf6ca3e260a2ba))
- fix broken payment layout in pay penalty track page ([b711f39](https://github.com/bcgov/cas-registration/commit/b711f392ce68bd9f85c71c1abfe5f5de505f2ba0))
- missing selection errors are cleared when selection is made ([fe54e58](https://github.com/bcgov/cas-registration/commit/fe54e5805d917b38ba9d2702a33dfc373fa6a59e))
- push correct fee description for penalties to elicensing ([656618a](https://github.com/bcgov/cas-registration/commit/656618aa8e496985179ff2fb88e128476c527395))
- update widgets to use `registry.formContext` instead of `formContext` directly ([e3d3ce6](https://github.com/bcgov/cas-registration/commit/e3d3ce61cd2c4d7e611b2748828206f72a1c7c90))

### Features

- add check in heml template for attachment storage pre-install ([d99129b](https://github.com/bcgov/cas-registration/commit/d99129bd5bab4aa95a088283d59de7945e41be70))
- replace hardcoded compliance penalty rate with new endpoint ([5b0af48](https://github.com/bcgov/cas-registration/commit/5b0af4875c13944827fb6e490e457c087020f842))

# [5.17.0](https://github.com/bcgov/cas-registration/compare/v5.16.0...v5.17.0) (2026-07-22)

### Bug Fixes

- reason for an elicensing adjustment now allows any message ([f69505d](https://github.com/bcgov/cas-registration/commit/f69505d075a3b14b5c200c82ff9a3044b1d17cd1))

### Features

- add back-dating logic for decreased compliance obligations ([66b9998](https://github.com/bcgov/cas-registration/commit/66b99980da82ccec84f3a3d8905da87fe7542516))
- add manual handling context for over-cap compliance units and improve handling logic ([5ebb366](https://github.com/bcgov/cas-registration/commit/5ebb366dc96ac96a19434900f505d81f8281511b))
- hide WCI banner when a file is uploaded ([a1ff2d3](https://github.com/bcgov/cas-registration/commit/a1ff2d34db1a64ec80cc793f2e92ff876e422885))

# [5.16.0](https://github.com/bcgov/cas-registration/compare/v5.15.1...v5.16.0) (2026-07-15)

### Bug Fixes

- **deps:** update node dependencies ([37bbd73](https://github.com/bcgov/cas-registration/commit/37bbd73c8f8089b4692f942d3e26c8b81c2bdc60))
- **deps:** update node dependencies ([0dd612b](https://github.com/bcgov/cas-registration/commit/0dd612b2dc26785b0fcea278a82dc63396480363))
- fix broken format in pay obligation and track payment page ([c00e875](https://github.com/bcgov/cas-registration/commit/c00e875eaabc49fc7f7410d229c8e0c338564744))
- use human-readable invoice PDF filenames on download ([5173d97](https://github.com/bcgov/cas-registration/commit/5173d97a1461837765b300ab5919e43a1b599133))

### Features

- add warning to WCI upload for LFOs ([528a8e2](https://github.com/bcgov/cas-registration/commit/528a8e287287ad9931d2b3fd1219875c8f28eea3))
- **compliance:** add new obligation status - interest not paid ([c3ef69e](https://github.com/bcgov/cas-registration/commit/c3ef69ee9e571cd412bd106435056241bab9daea))
- operation-level activities appear at top of list on Review Facility Information page ([31237f4](https://github.com/bcgov/cas-registration/commit/31237f4603c90d0987ba3633579e62e84e76ccea))

## [5.15.1](https://github.com/bcgov/cas-registration/compare/v5.15.0...v5.15.1) (2026-07-07)

### Bug Fixes

- added correct operator filtering in ReportingDashboardService ([914ec24](https://github.com/bcgov/cas-registration/commit/914ec24dacc85af589c24d577e000854c1c47728))

# [5.15.0](https://github.com/bcgov/cas-registration/compare/v5.14.0...v5.15.0) (2026-06-30)

### Bug Fixes

- disable broken JSON schema validator ([b082681](https://github.com/bcgov/cas-registration/commit/b08268188e4bc1e5ebdad236fba2fbfa0ef23517))
- inline validation on empty facility form ([514303a](https://github.com/bcgov/cas-registration/commit/514303a18cad4c92f6e090939078c44f21573e5a))

### Features

- filter get_regulated_products by year w/ today as default ([9fb0ce3](https://github.com/bcgov/cas-registration/commit/9fb0ce3947e6bdbd0081944eeb2f5f1318ab6934))
- support fetching and merging BCO and BCE units with vintage filtering ([b38e5b3](https://github.com/bcgov/cas-registration/commit/b38e5b3310180f251ae634f80bb10d78a4e07355))

# [5.14.0](https://github.com/bcgov/cas-registration/compare/v5.13.1...v5.14.0) (2026-06-18)

### Bug Fixes

- disable adding unevaluatedProperties if activity alumina + tests ([8ce048d](https://github.com/bcgov/cas-registration/commit/8ce048db578e5abdbaf707fc45c69b5ef6f5271d))
- handle credited emissions below 1 in NewEarnedCreditsHandler ([05d48f9](https://github.com/bcgov/cas-registration/commit/05d48f954049dc2a8a994259f7981d3e61707117))
- make compliance summaries action column consistent ([97b7a2c](https://github.com/bcgov/cas-registration/commit/97b7a2ccdb2d7420ca0a70a3ee4633a732926539))

### Features

- add valid date fields to RegulatedProduct ([df58ddb](https://github.com/bcgov/cas-registration/commit/df58ddb4cc5f8edf296f7c6a4f26747b31d5fa31))

## [5.13.1](https://github.com/bcgov/cas-registration/compare/v5.13.0...v5.13.1) (2026-06-11)

# [5.13.0](https://github.com/bcgov/cas-registration/compare/v5.12.0...v5.13.0) (2026-06-08)

### Bug Fixes

- dhi must use CMD exec form not shell form ([dc495bb](https://github.com/bcgov/cas-registration/commit/dc495bb341cb4e0c6da0eca99da50374cbd64b9b))
- make annualFuelAmount required on the front-end forms (to match backend requirements) ([6e563e5](https://github.com/bcgov/cas-registration/commit/6e563e5c9a88d2b4b7f22e0eb67be6ec5f8c53fa))
- Shortcircuit SFO without products with banner + error message to resolve the incorrect error message on production data page with only unregulated products ([9a57d36](https://github.com/bcgov/cas-registration/commit/9a57d363700f3509fc9035d4d1fadfea7a8b1abb))
- uploaded file name can now exceed 100 characters ([88e0ab0](https://github.com/bcgov/cas-registration/commit/88e0ab0dc11aa173f99b961d95de9e15e8390800))

### Features

- add compliance guidance card to help menu, banner to obligation review and request credits pages, and update helpful links ([622f2ef](https://github.com/bcgov/cas-registration/commit/622f2ef7164775ce2390800c234c62eeed32e684))

# [5.12.0](https://github.com/bcgov/cas-registration/compare/v5.11.0...v5.12.0) (2026-06-01)

### Bug Fixes

- annual fuel amount total displays properly for the first fuel ([96b0427](https://github.com/bcgov/cas-registration/commit/96b04275261db5f238ade7b5000e75dda6f075df))
- emission summary correctly shows venting-non useful emissions as reporting only ([9fb80e5](https://github.com/bcgov/cas-registration/commit/9fb80e5cd3df5dc2f4ef983ecca375c925dc51dc))
- exclude report_product_id on review changes page and add product_id to schema to deal with supp report creating false diffs ([8398a4f](https://github.com/bcgov/cas-registration/commit/8398a4f8af4e9f48c8b6b72dff6cbb7dec1ceb4b))
- highlight required fields on non-attributable emissions form and clean up schema ([7ac5eb5](https://github.com/bcgov/cas-registration/commit/7ac5eb565336d1db220bb70096940d2f04b51fc5))
- undo pr 4616, remove report_product_id from noisy diff keys, and filter false positives from allocation of emissions categorized changes ([7b94583](https://github.com/bcgov/cas-registration/commit/7b9458363633bdb305d3820becc37a1b574478f2))

### Features

- add NAICS code support to report operation table ([7a01acd](https://github.com/bcgov/cas-registration/commit/7a01acd512dd6d6da1220b9d362f14ec541e38fd))
- o&g NP NC emission allocation validator ([2e66a41](https://github.com/bcgov/cas-registration/commit/2e66a41adb0067954bbecde0a5acdaa07de56e00))
- rename facility report download file name ([dfd122f](https://github.com/bcgov/cas-registration/commit/dfd122fd2a3f3ce6c94fd2296afca2b2745c3684))

# [5.11.0](https://github.com/bcgov/cas-registration/compare/v5.10.0...v5.11.0) (2026-05-14)

### Bug Fixes

- correct paginate_results typo ([766b27e](https://github.com/bcgov/cas-registration/commit/766b27e51fc4eba693d656b560f9c7b4d015091c))
- remove validator blocking expected LFO facility behaviour ([5ff5eb4](https://github.com/bcgov/cas-registration/commit/5ff5eb43b1d7652725426ba95ac63fa298526cb3))
- short circuit the ProductionDataForm to allow LFO facilities to bypass without a regulated product ([f1d38a0](https://github.com/bcgov/cas-registration/commit/f1d38a059572c55c2f6b5b68345047fa42ad73d7))
- validator should not consider regulated_products required for reporting-only operations ([2a318e0](https://github.com/bcgov/cas-registration/commit/2a318e019c1ea367512e4f5a8e1de7b5d27bc434))

### Features

- added in-line units for product-related data in ProductionData, ComplianceSummary, and FinalReview pages ([b1aa9a2](https://github.com/bcgov/cas-registration/commit/b1aa9a2e6a632a371b331b3c10f435cc5bf3c3a6))
- replaced generic 'production unit' str with actual unit for each product in FinalReview page ([9ee4f0a](https://github.com/bcgov/cas-registration/commit/9ee4f0a0b0ea2fd951b55cf82b7afec0784bfd32))

# [5.10.0](https://github.com/bcgov/cas-registration/compare/v5.9.0...v5.10.0) (2026-05-07)

### Bug Fixes

- **deps:** update node dependencies ([3e7f8d6](https://github.com/bcgov/cas-registration/commit/3e7f8d60f9a4c8b3910ccd72c77f180ee4b465ae))
- fix error message handling for validation errors ([7b6ee4d](https://github.com/bcgov/cas-registration/commit/7b6ee4d232e0a7dfc7607cb10336604047902978))
- remove unevaluated methodology fields in activity raw fixture + re-enable report_validation for e2e tests ([813336f](https://github.com/bcgov/cas-registration/commit/813336f457034dac17193be2d9c20d8be6e0facb))

### Features

- add `SubmittedAttachmentsSection` for displaying attachments in submitted reports ([1034ffb](https://github.com/bcgov/cas-registration/commit/1034ffba8a6c534adfb307d2967ca0aec565646d))
- add reporting pages to cas-view-only role ([54d9a8a](https://github.com/bcgov/cas-registration/commit/54d9a8af9fda0f6e53f8a60e1515b5dcb2f8a949))

# [5.9.0](https://github.com/bcgov/cas-registration/compare/v5.8.0...v5.9.0) (2026-04-28)

### Bug Fixes

- Correct ProductEmissionIntensity for RY2025, Chemical Pulp product ([4cb9ddc](https://github.com/bcgov/cas-registration/commit/4cb9ddcbaaf670c12f0678351168ba54210bb744))
- **deps:** update dependency python-dotenv to ^1.2.2 [security] ([ccaf82f](https://github.com/bcgov/cas-registration/commit/ccaf82f2a41871d6d5daf9fea6f0b275749d2bf2))
- **deps:** update dependency uuid to v14 [security] ([a27762f](https://github.com/bcgov/cas-registration/commit/a27762fe25a706ba7acd51a87a1c26b94084330e))
- preserve boolean capture_emissions in transformReportAdditionalData ([f0b3daf](https://github.com/bcgov/cas-registration/commit/f0b3dafd82b848cfbaf42b87c523fd9acf6a2366))
- production methodology other description now shows up on final review page ([b4a4fb1](https://github.com/bcgov/cas-registration/commit/b4a4fb11316024526e4cdb42c6b08900ec683073))

### Features

- add validation by fuel type for report_fuel/report_methodology records ([9aeee75](https://github.com/bcgov/cas-registration/commit/9aeee75f63512905d0945c3a224fc2675f02321a))
- added emission to gas_type_schema in form_builder so that emission label is generated dynamically based on selected gas type ([80e1031](https://github.com/bcgov/cas-registration/commit/80e1031b6e6332336754c62e6a3c4f1b0f9c463c))
- added Reporting Year to internal users' Attachments grid with filtering ([b38e62c](https://github.com/bcgov/cas-registration/commit/b38e62cb6291091995b86a04f64390d92cb301b7))
- displays verification page description info text on EIO report ([2934f2e](https://github.com/bcgov/cas-registration/commit/2934f2ebd9966ad9663f58ad661fb75d49845361))
- make error message noticeable ([1413f94](https://github.com/bcgov/cas-registration/commit/1413f94dd9abde4e7e1e6108827e954e45608802))

### Reverts

- Revert "chore: limit nested formData to section properties" ([265ee9d](https://github.com/bcgov/cas-registration/commit/265ee9d4643b705385c088ef5f71673a87a950fb))

# [5.8.0](https://github.com/bcgov/cas-registration/compare/v5.7.0...v5.8.0) (2026-04-15)

### Features

- add app version in footer ([76e72bc](https://github.com/bcgov/cas-registration/commit/76e72bc8c9a72fe572c9289410f6cdab335a0d18))
- add help text to natural and field gas ([2455ccb](https://github.com/bcgov/cas-registration/commit/2455ccb759b7e145857b25915bce94ac6112e393))
- append operation name and version id to reporting flow ([b60d1bb](https://github.com/bcgov/cas-registration/commit/b60d1bb97b263a50adcecc81e36d07f5fba15887))

# [5.7.0](https://github.com/bcgov/cas-registration/compare/v5.6.0...v5.7.0) (2026-03-31)

### Features

- add "Requires manual handling" status to ComplianceReportVersion ([4ead9d0](https://github.com/bcgov/cas-registration/commit/4ead9d08cbde505d2581f0328c4599dbb0296c64))

# [5.6.0](https://github.com/bcgov/cas-registration/compare/v5.5.0...v5.6.0) (2026-03-19)

### Bug Fixes

- use base image matching pgo ([0584faa](https://github.com/bcgov/cas-registration/commit/0584faab10d866f5bd3d73970d01be8e354c7b7d))

### Features

- **compliance:** add `max_credit_usage_percentage` field to CompliancePeriod model ([1af3c98](https://github.com/bcgov/cas-registration/commit/1af3c98357b1d749cb00877a62161b747e5e018b))

# [5.5.0](https://github.com/bcgov/cas-registration/compare/v5.4.3...v5.5.0) (2026-03-13)

## [5.4.3](https://github.com/bcgov/cas-registration/compare/v5.4.2...v5.4.3) (2026-03-13)

### Bug Fixes

- pulp and paper calculations for 2024 restored to 2024 logic ([620196b](https://github.com/bcgov/cas-registration/commit/620196b94d789a41156bfb52c540b84e438c7c29))

## [5.4.2](https://github.com/bcgov/cas-registration/compare/v5.4.1...v5.4.2) (2026-03-10)

### Bug Fixes

- not applicable methodology (2024) now skips pulp and paper validation ([e9a4eac](https://github.com/bcgov/cas-registration/commit/e9a4eac42cd973a0483c962b1dd0a470babde2bc))

## [5.4.1](https://github.com/bcgov/cas-registration/compare/v5.4.0...v5.4.1) (2026-03-04)

# [5.4.0](https://github.com/bcgov/cas-registration/compare/v5.3.1...v5.4.0) (2026-03-04)

### Bug Fixes

- fix not started status on reporting grid ([71df83c](https://github.com/bcgov/cas-registration/commit/71df83c2b6e76afca8fee5230e4f556a653c2e25))

### Features

- Add email template for notice of penalty paid ([cb3ef78](https://github.com/bcgov/cas-registration/commit/cb3ef78a9b5ddaee3cf60a78aebbf5785bf54edb))

## [5.3.1](https://github.com/bcgov/cas-registration/compare/v5.3.0...v5.3.1) (2026-02-28)

# [5.3.0](https://github.com/bcgov/cas-registration/compare/v5.2.0...v5.3.0) (2026-02-27)

### Bug Fixes

- populate obligation.invoice_number immediately on create_invoice() success ([b3ace57](https://github.com/bcgov/cas-registration/commit/b3ace5747ca4e8a0d6a57a4dc11ccbd0596ec41e))

### Features

- add regulated_name tooltips to activity selectors ([91156bb](https://github.com/bcgov/cas-registration/commit/91156bbab1bd7f919f036bdc67ba5ca0e264b11b))
- adding new table to track overrides for naics regulatory values ([3b1d212](https://github.com/bcgov/cas-registration/commit/3b1d2124f3da1762dab50ac7096febfa59d72b53))
- create multiselectwidgetwithtooltip ([a1058cb](https://github.com/bcgov/cas-registration/commit/a1058cb8de3d231f6b1d7eed7a66f7202205b148))
- replace hardcoded due date with compliance period's compliance_deadline through new endpoint ([52e0330](https://github.com/bcgov/cas-registration/commit/52e03309f8c2450215a88a3f3f718212d1475213))

# [5.2.0](https://github.com/bcgov/cas-registration/compare/5.1.0...5.2.0) (2026-02-19)

### Bug Fixes

- add error handling and encapsulate pgtrigger disable/enable logic in custom_migrate command ([02f1d65](https://github.com/bcgov/cas-registration/commit/02f1d6596c0a5d779c0a83ff966fdc18c7f9cbc0))
- add merge_group sha to happo skip ([d304719](https://github.com/bcgov/cas-registration/commit/d304719d8b675be72dde3399a37dcaaab15d871e))
- create manual handling supp decrease report if prev report increased emission with void + adjustment ([a48b5ce](https://github.com/bcgov/cas-registration/commit/a48b5cef49760583673764b14fdd33772797aa09))
- remove next-runtime-env to resolve vulnerability ([b4d1c4a](https://github.com/bcgov/cas-registration/commit/b4d1c4a6fed3d1d62a1d013e54a483f97cce0efb)), closes [#195](https://github.com/bcgov/cas-registration/issues/195) [#196](https://github.com/bcgov/cas-registration/issues/196)
- update broken bccr api - unit list ([86fc69f](https://github.com/bcgov/cas-registration/commit/86fc69f0f268a5680908c37fc2e931c9a165b245))

### Features

- adding new pulp and paper lime recovery kiln product ([994fea1](https://github.com/bcgov/cas-registration/commit/994fea1ab564d36eb4aa10fef687638623593bfe))

# [5.1.0](https://github.com/bcgov/cas-registration/compare/5.0.1...5.1.0) (2026-02-04)

### Bug Fixes

- fix overlapping records in elicensing interest rate task ([a5e3ef6](https://github.com/bcgov/cas-registration/commit/a5e3ef6fbfe224657e2c169ce2afb71e3431d5b5))
- keep analyst suggestion editable after non-final submission ([b9b5464](https://github.com/bcgov/cas-registration/commit/b9b5464af07bed60f5343444711eb52d9cc25a9e))
- Update dockerfile with Seperh's fix to get favicon on dev and prod ([f7216d7](https://github.com/bcgov/cas-registration/commit/f7216d772005156e801d6b0139389e9929be93a7))

### Features

- seed 2025 compliance period ([0fc09ca](https://github.com/bcgov/cas-registration/commit/0fc09ca2958c16f37ee6cbd9bd7d1db9a94bc401))
- user friendly activity names ([48ed56c](https://github.com/bcgov/cas-registration/commit/48ed56c620c726fe8da66afccffa798adf5ac357))

## [5.0.1](https://github.com/bcgov/cas-registration/compare/5.0.0...5.0.1) (2026-01-27)

### Bug Fixes

- slow navigation after save and continue in reporting app ([1d917e3](https://github.com/bcgov/cas-registration/commit/1d917e39c1dfaaccf8ba2d33dd0bda3b1f4d8775))

# [5.0.0](https://github.com/bcgov/cas-registration/compare/4.7.1...5.0.0) (2026-01-15)

### Bug Fixes

- set operation type to EIO when switching to EIO purpose in OperationInformationForm - fix existing bug ([117d01c](https://github.com/bcgov/cas-registration/commit/117d01c6269a2b3c244a4169646cc79e29862899))

### Features

- migrate ESLint to v9 ([ee5836f](https://github.com/bcgov/cas-registration/commit/ee5836f856cf0d77af28d33dff9122fead37feb3))
- upgrade Next.js version to 16.1 and make necessary changes ([b640e55](https://github.com/bcgov/cas-registration/commit/b640e55454852e52148593a9b4bf9bf909953760))

## [4.7.1](https://github.com/bcgov/cas-registration/compare/cas-obps-backend-migration-test-0.2.0...4.7.1) (2026-01-15)

### Bug Fixes

- use correct kebab-case for task_ids in dags ([819bfdd](https://github.com/bcgov/cas-registration/commit/819bfdd9ec205e41f538ebb7471c6fdabf14413c))

# [4.7.0](https://github.com/bcgov/cas-registration/compare/v4.6.1...v4.7.0) (2026-01-07)

### Bug Fixes

- Change lowest credited_emissions from > 0 to >= 1 to prevent earned credits record creation at <1 && >0 ([aa74cbb](https://github.com/bcgov/cas-registration/commit/aa74cbb43f65b70fd444d3871c22df2a33456810))
- changed unique-email-per-contact constraint so that it doesn't apply to archived contacts ([d6ad0fd](https://github.com/bcgov/cas-registration/commit/d6ad0fddabcee60d4cbcf2b09f4fe2eb71a260e9))
- check for previous base path change before redirecting on cancel button to fix chunk load error ([26368b2](https://github.com/bcgov/cas-registration/commit/26368b2a008dca068868fef220c37a802b721293))
- dag problems cause tasks to fail ([d76f8cb](https://github.com/bcgov/cas-registration/commit/d76f8cbfdce8220f83a0a0dfb6ccc17296cb585c))
- grant UPDATE on elicensing_invoice for industry users (decreased obligation flow) ([e6ce9cd](https://github.com/bcgov/cas-registration/commit/e6ce9cdfe9feff6daad6a8270cfcca5b0f68d346))
- make backend-rollout wait non-blocking for dag ([3e96071](https://github.com/bcgov/cas-registration/commit/3e96071b0d34d7cdd90bfb5d0f9e9433a55e8133))
- mock time now doesn't crash when the cookie value is undefined ([314b7ae](https://github.com/bcgov/cas-registration/commit/314b7ae87b4927c3ce8386ae795a3e68abdb0d9e))
- use proper env detection for secure cookies ([eb33f63](https://github.com/bcgov/cas-registration/commit/eb33f633f090bd55ca27f4943e3da93f5cda2987))

### Features

- add betterstack to dev namespace ([9a6a6b8](https://github.com/bcgov/cas-registration/commit/9a6a6b874f51453a895cb9d57fc45cdf589d6d60))

## [4.6.1](https://github.com/bcgov/cas-registration/compare/v4.6.0...v4.6.1) (2025-12-09)

### Bug Fixes

- Add display logic for late submission penalty on invoices grid ([cba99ec](https://github.com/bcgov/cas-registration/commit/cba99eca29d506a951a1d10c4c9a70cc8991f3fd))

# [4.6.0](https://github.com/bcgov/cas-registration/compare/v4.5.0...v4.6.0) (2025-12-03)

### Bug Fixes

- add account type validation to BCCR integration ([ff669cd](https://github.com/bcgov/cas-registration/commit/ff669cd4d28fc51b04d55f1e010f9ebf9046e47a))
- add minwidth to invoice column to fix the dancing issue ([16b1d77](https://github.com/bcgov/cas-registration/commit/16b1d770a49761107e381ecc2b9c0790ae3e30a8))
- align internal obligation routing and internal obligation/penalty/interest tasklist ([1d2a42b](https://github.com/bcgov/cas-registration/commit/1d2a42b341984fcc6c8ce9c6c76b5101ddbdb394))
- calculate an effective_deadline to determine when to apply large penalty ([a73be06](https://github.com/bcgov/cas-registration/commit/a73be0636f344143abd62e3594b49fa728b15998))

### Features

- access to the compliance dashboard if the operation been transferred ([aab662e](https://github.com/bcgov/cas-registration/commit/aab662ebf32f036e996f5b8fa9166c3a1706f3a5))
- adding database time mocking capability ([9b7bcec](https://github.com/bcgov/cas-registration/commit/9b7bcec6cba71f7c68dd1e4995c4e17a1ccb2b69))
- new reporting api v2 structure ([59e3ef8](https://github.com/bcgov/cas-registration/commit/59e3ef811979bfee8a6f8e01b0655d6b14f7f97a))

### Reverts

- Revert "chore: temp comment to force taking screenshots" ([2486264](https://github.com/bcgov/cas-registration/commit/2486264cf78ed27cf2a3fefcfad840ce9a3f2de8))
- Revert "chore: temp code to force taking screenshots" ([4379709](https://github.com/bcgov/cas-registration/commit/4379709bef71a43e1d19fa14a47f28ea98ef405f))

# [4.5.0](https://github.com/bcgov/cas-registration/compare/v4.4.0...v4.5.0) (2025-11-26)

### Bug Fixes

- create manual handling handler ([5dcebb8](https://github.com/bcgov/cas-registration/commit/5dcebb8d5721fa7b26b845b26f0e32a646755763))
- deleted registration documents stay on the storage to match history records ([6516d00](https://github.com/bcgov/cas-registration/commit/6516d00b3b56f6c086356b63327f8812cbbc7361))
- ensure invoice is refreshed before processing compliance updates ([070b6e4](https://github.com/bcgov/cas-registration/commit/070b6e4b6596b99bacd5e3cea90e93c38c8c7df2))
- file name can get too long when filing supplementary reports ([3d4a607](https://github.com/bcgov/cas-registration/commit/3d4a60788559e2ea4befcd9cfb3ea1454c49e44d))
- handle no obligation or earned credits to earned credits ([3ad3419](https://github.com/bcgov/cas-registration/commit/3ad3419f722a2be5bfc7ece929cd143c5c123a3c))
- Move status name update to backend before filtering as annotated field display_name to fix filtering and sorting ([d5d04db](https://github.com/bcgov/cas-registration/commit/d5d04dbf581748608e82ef67de0f3c0dbaf0d721))

### Features

- add late submission penalty calculation ([1e3e05e](https://github.com/bcgov/cas-registration/commit/1e3e05e5b26763b827f8feba10a35c3afa4223fe))
- add penalty status tracking and refactor penalty creation workflow ([91adf84](https://github.com/bcgov/cas-registration/commit/91adf8402de74c627c30504f7a7b316619e4e0e2))
- add search columns and sorting to the invoice grid ([1cfe42f](https://github.com/bcgov/cas-registration/commit/1cfe42f937407744091414002483e0fbe37b0d36))
- change wording on download page and pdf depending on if it's from a penalty page ([a55bfdc](https://github.com/bcgov/cas-registration/commit/a55bfdce836858da02a3e6769f168914206b4bb6))
- sent email when supp report creates new obligation past deadline ([e38cca8](https://github.com/bcgov/cas-registration/commit/e38cca82e5c465ab321dde765f61e5c7bf1e4f73))

# [4.4.0](https://github.com/bcgov/cas-registration/compare/v4.3.0...v4.4.0) (2025-11-14)

### Bug Fixes

- add cc_ghg_regulator parameter to \_send_email_or_raise function for email notifications ([e11835a](https://github.com/bcgov/cas-registration/commit/e11835a53922a12a5e8094f5f3df5f4c5e1e7cf9))
- add newRecord field to sub-account creation payload ([c3d9706](https://github.com/bcgov/cas-registration/commit/c3d9706c71e928db0a3d77832218963a4020de89))
- adding rls and permissions for director to manipulate facility transfers ([d2924bc](https://github.com/bcgov/cas-registration/commit/d2924bc06b73220a8e83eda275019072e05846e2))
- bypass rls during invoice refresh process ([90dc733](https://github.com/bcgov/cas-registration/commit/90dc733efe6ff9aa3ccdbb218cfdad62291cfab0))
- create link in apply compliance units tasklist ([49079a8](https://github.com/bcgov/cas-registration/commit/49079a88208c325e3203c97a14fcbcca3dc6c491))
- cronjob not always available in time for db reset airflow trigger ([2351011](https://github.com/bcgov/cas-registration/commit/23510112f471fbf58dd289a95f1179a36a48ede5))
- director can remove the appropriate through table when deleting an operation transfer ([e7bfdfb](https://github.com/bcgov/cas-registration/commit/e7bfdfb7a27eaf88709cc989d2fc4cd0b8036af9))
- fix error handling for account ownership validation ([4a3a2c3](https://github.com/bcgov/cas-registration/commit/4a3a2c35215ddd1ede1ecb8906aa845b971ef64f))
- fix typo in obligation unmet email ([859350a](https://github.com/bcgov/cas-registration/commit/859350a20696f11c7f955796355f95ede6a677f6))
- get the first ec record to handle cases with no existing records ([ef4295b](https://github.com/bcgov/cas-registration/commit/ef4295b0fd5955268378008f9a15f3b6df66259e))
- set penalty status to NOT_PAID when creating automatic overdue penalty ([5fc9dc5](https://github.com/bcgov/cas-registration/commit/5fc9dc53794fe87b5c87dba37f79d42ed8f1d339))
- supplementary report version service duplicates attachments on the storage ([3f30579](https://github.com/bcgov/cas-registration/commit/3f3057998883adf2b0fc09c214e01b218b96aabf))
- update type from number to string ([bb2847e](https://github.com/bcgov/cas-registration/commit/bb2847e4559b142116b05abde217ffe8d10e2dc1))
- update email template list formatting from unordered to ordered ([07a3f25](https://github.com/bcgov/cas-registration/commit/07a3f258e9473e8ec210a25aa2c9ea784a7615a5))
- update obligation management link visibility based on penalty status ([3ddf260](https://github.com/bcgov/cas-registration/commit/3ddf2603cae570d0f1fe43c29f8a091272c49288))
- use compliance period year as the vintage year for units ([b0fb1d1](https://github.com/bcgov/cas-registration/commit/b0fb1d18fa7d561ac7e35312e11eb585d4aa89c1))

### Features

- add emission allocation validation on submit ([485e3a5](https://github.com/bcgov/cas-registration/commit/485e3a506fe40ed4e4158186bea6a33490a30d25))
- authorize cas_director to transfer ([20b0eee](https://github.com/bcgov/cas-registration/commit/20b0eee332b6c5e38a4f343c5153e26a6eb14a4f))
- Create alert notes for if a compliance summary is declined automatically from creation of supp reports ([b03f640](https://github.com/bcgov/cas-registration/commit/b03f640248ad0a6e6d7e393114e5f572b8d70542))

# [4.3.0](https://github.com/bcgov/cas-registration/compare/v4.1.0...v4.3.0) (2025-10-31)

### Bug Fixes

- add schedule_month to scheduled task sync ([8729eb4](https://github.com/bcgov/cas-registration/commit/8729eb48b314126f5c558c7b7786f0d5c374bcb1))
- can access track status of issuance page when credits requested ([df4c5ac](https://github.com/bcgov/cas-registration/commit/df4c5ace05462106efa2c2a1e05ba066c6a61aee))
- compliance emails use operation and operator name from reporting ([c7808be](https://github.com/bcgov/cas-registration/commit/c7808bed3bb086fd2901138bf7b14334b8f2a88b))
- compliance issues after transferring an operation ([109126b](https://github.com/bcgov/cas-registration/commit/109126b58014aa765930539845b5a5afd71e2a99))
- drop vestigial param ([2e54cf0](https://github.com/bcgov/cas-registration/commit/2e54cf07da93b48bbaeb1cdaf43d60d3f32cacac))
- ensure tags already released to main are only immutable ([327ebfe](https://github.com/bcgov/cas-registration/commit/327ebfe10c2c079cb662889feee1138e5d23afb2))
- explicitly set service account ([603a1eb](https://github.com/bcgov/cas-registration/commit/603a1eb157493c31e8626d0bcf9574bcd293f4d5))
- import from correct subpackage ([1ac0107](https://github.com/bcgov/cas-registration/commit/1ac0107a82f35bf4d59f67f092b028230ab6a17b))
- imports incompatible with Airflow 2 ([fdfe364](https://github.com/bcgov/cas-registration/commit/fdfe364162703c213f79a49a1f39d29d99f77727))

### Features

- consider both payments and adjustments when determining final penalty accrual end date ([7a3c084](https://github.com/bcgov/cas-registration/commit/7a3c084c5beffbeae1e96fc452ac0ce40118d6d7))
- DecreasedCreditHandler can handle all statuses except approved ([e5eab16](https://github.com/bcgov/cas-registration/commit/e5eab161fe2007ed37c5bef50821ed36b475f1fd))
- invoice grid for external users ([2a16c63](https://github.com/bcgov/cas-registration/commit/2a16c6350250a5e0bc6012501bc0983b2e9bbec1))
- restrictions on updates after final analyst suggestions ([acb95cf](https://github.com/bcgov/cas-registration/commit/acb95cfe01b55055a1590ea77315d519709ee647))
- services to send obligation due email ([c1e02b6](https://github.com/bcgov/cas-registration/commit/c1e02b679a11106fab0fa13ecd818b87e3d4e0c9))
- services to send obligation met email ([84cf6d8](https://github.com/bcgov/cas-registration/commit/84cf6d89f5b129894fc2db41bfc8591f0c43332d))
- services to send obligation reminder email ([026766d](https://github.com/bcgov/cas-registration/commit/026766dd9fc7f865ff90f8a25f0d853acdf4e92a))
- update payment instructions UI with clearer language and add CleanBC logo ([f94265a](https://github.com/bcgov/cas-registration/commit/f94265a4fe5a10840e4ff287ca21bd38def6876d))

# [4.2.0](https://github.com/bcgov/cas-registration/compare/v4.1.0...v4.2.0) (2025-10-15)

### Bug Fixes

- compliance emails use operation and operator name from reporting ([c7808be](https://github.com/bcgov/cas-registration/commit/c7808bed3bb086fd2901138bf7b14334b8f2a88b))
- drop vestigial param ([2e54cf0](https://github.com/bcgov/cas-registration/commit/2e54cf07da93b48bbaeb1cdaf43d60d3f32cacac))

### Features

- consider both payments and adjustments when determining final penalty accrual end date ([7a3c084](https://github.com/bcgov/cas-registration/commit/7a3c084c5beffbeae1e96fc452ac0ce40118d6d7))
- DecreasedCreditHandler can handle all statuses except approved ([e5eab16](https://github.com/bcgov/cas-registration/commit/e5eab161fe2007ed37c5bef50821ed36b475f1fd))
- services to send obligation due email ([c1e02b6](https://github.com/bcgov/cas-registration/commit/c1e02b679a11106fab0fa13ecd818b87e3d4e0c9))
- update payment instructions UI with clearer language and add CleanBC logo ([f94265a](https://github.com/bcgov/cas-registration/commit/f94265a4fe5a10840e4ff287ca21bd38def6876d))

# [4.1.0](https://github.com/bcgov/cas-registration/compare/v4.0.1...v4.1.0) (2025-10-01)

### Bug Fixes

- update declined issuance note to include appeal information and registry links ([7c18e44](https://github.com/bcgov/cas-registration/commit/7c18e4428234014c6374576eb98fbd249f56db6d))

### Features

- add conditional messaging for declined issuance with supplementary report ([66ef3de](https://github.com/bcgov/cas-registration/commit/66ef3debe5bca105369381447959385407824432))
- automated task to generate invoices on a specific-date ([b997a99](https://github.com/bcgov/cas-registration/commit/b997a996636150074230aabd0b222617eaab146d))
- user warning when operations are missing contact ([c13ff25](https://github.com/bcgov/cas-registration/commit/c13ff25f97817d5e0b189116306256716dc1ec7c))

## [4.0.1](https://github.com/bcgov/cas-registration/compare/v4.0.0...v4.0.1) (2025-09-25)

### Bug Fixes

- allow reporters to request issuance of earned credits ([094a4b2](https://github.com/bcgov/cas-registration/commit/094a4b2f820e4f4d5eacc4ff1b78d2ea52a00243))

# [4.0.0](https://github.com/bcgov/cas-registration/compare/v3.20.0...v4.0.0) (2025-09-23)

### Bug Fixes

- limit review changes to 20 facilities ([a5307f0](https://github.com/bcgov/cas-registration/commit/a5307f043ccfd1f32f9f13c3b87dd377c50e6299))
- update alert icon color to use BC_GOV_YELLOW constant ([e4b70f4](https://github.com/bcgov/cas-registration/commit/e4b70f49c81e322c8571c6d158e0f0e72682ad62))
- update issuance status permissions to include CAS_ANALYST role and modify declined message ([f5ec860](https://github.com/bcgov/cas-registration/commit/f5ec860b40d6a3730c802b7d6429050bf11314de))

### Features

- add iconColor prop to AlertNote component for direct color control ([cc6612b](https://github.com/bcgov/cas-registration/commit/cc6612b6243ea8ef6684082495b43db2e66f874d))
- elicensing invoices grid ([0e11bef](https://github.com/bcgov/cas-registration/commit/0e11befacd83320ce61af56eb2ad8278c75855ca))
- Emission Allocation form: alert note for missing product ([7faaa28](https://github.com/bcgov/cas-registration/commit/7faaa280c2b11bbd120d5163211ed10c360545e2))
- remove transactions link from compliance dashboard menu ([e9bc2db](https://github.com/bcgov/cas-registration/commit/e9bc2db9ca7f1a99dfea7176ae64e1f0754d8e95))
- services to send emails when earned credits are requested ([44ad04c](https://github.com/bcgov/cas-registration/commit/44ad04ce5647af080a60898a553d0fe8f9f7be5a))
- supercede compliance versions with no binding actions ([2b3b3de](https://github.com/bcgov/cas-registration/commit/2b3b3de0b06bd404c17e3b35c07fef28a6287a61))
- use compliance report version id for signal consumer ([5a982b7](https://github.com/bcgov/cas-registration/commit/5a982b728c2c5d45b6a7f6ef923e55fd25330302))

# [3.20.0](https://github.com/bcgov/cas-registration/compare/v3.19.0...v3.20.0) (2025-09-17)

### Bug Fixes

- dag trigger chart should use APIv1 until update ([753b4bc](https://github.com/bcgov/cas-registration/commit/753b4bc9ae4137d39aa54092a3407029272f6cbd))

### Features

- automated email notification for obligations ([1356233](https://github.com/bcgov/cas-registration/commit/13562338836e4f0452a2d95a02a51cc8a36d3722))
- Industry user can no longer delete obligation/earned credits + add RLS policy for complianceReportVersion + update related tests ([9955fb2](https://github.com/bcgov/cas-registration/commit/9955fb2d84a12a0ae8ba44156e2bbe9db7a5b6a0))

# [3.19.0](https://github.com/bcgov/cas-registration/compare/v3.18.0...v3.19.0) (2025-09-15)

### Bug Fixes

- fix asdf plugin commands ([5288842](https://github.com/bcgov/cas-registration/commit/5288842a5eaeb3b0787452930f02c74f19405c8f))
- helm fails due to non-writable directory ([f412609](https://github.com/bcgov/cas-registration/commit/f4126091665b681e1d74772414211f7052a42a13))
- remove validation ownership check when requesting issuance ([cd57a4c](https://github.com/bcgov/cas-registration/commit/cd57a4c20bde4f58cade3cf13f5d12d0eff3521d))
- update libgdk-pixbuf package name for Python 3.12.11 ([0ec0482](https://github.com/bcgov/cas-registration/commit/0ec0482d76855d836ec9c3bfd86afec01fd9a281))

### Features

- add cc field for ghg regulator in email service and update tests ([d3f0b11](https://github.com/bcgov/cas-registration/commit/d3f0b119a1ff53b6db745388c010e97a43c0aa0d))
- added help text for email on external user Profile page, with link to redirect to their Contact page ([3eb6e72](https://github.com/bcgov/cas-registration/commit/3eb6e723a190c12afe643df82d5fa32550d8caf1))
- common alert field template factory function ([bd1f1b7](https://github.com/bcgov/cas-registration/commit/bd1f1b7fde9181ce9c6c0d03141d4b64c2cc7f5f))
- enhance trivy scanning workflow ([f30017b](https://github.com/bcgov/cas-registration/commit/f30017bd6b20fdff2ba7f840c9b8d4f8a461c9a1))
- internal past reports grid ([d2a8e6c](https://github.com/bcgov/cas-registration/commit/d2a8e6cbd30aa1ebfde5214bb06c21ca47b7e887))
- update issuance declined message with appeal info and show analyst comments for director view ([18b4a63](https://github.com/bcgov/cas-registration/commit/18b4a637baa056010267e53889e054ca419def1c))

### Reverts

- Revert "chore: trigger nx-affected to ensure e2e tests are working as expected" ([97c5d22](https://github.com/bcgov/cas-registration/commit/97c5d22c0caea3159fd915c15b890c79158c13ac))

# [3.18.0](https://github.com/bcgov/cas-registration/compare/v3.17.1...v3.18.0) (2025-09-09)

### Bug Fixes

- add keycloak and next auth secrets ([0f57840](https://github.com/bcgov/cas-registration/commit/0f578407599a73a613e08939dae69ca9d2afc37b))
- facility service restricts editing bcghgid to only director role ([e2c76ce](https://github.com/bcgov/cas-registration/commit/e2c76ce0fc7702f5c75dd0766ceb19c98d7cd662))
- prevent double submission in review components by checking isSubmitting flag ([2257e18](https://github.com/bcgov/cas-registration/commit/2257e18447dc5cb25657b0ab35970435be9b299b))

### Features

- add `previous_version` field to ComplianceReportVersion model ([cbc82a8](https://github.com/bcgov/cas-registration/commit/cbc82a8672024b16c6658b18518bec1156e3fb8f))
- add automatic overdue penalty flow for industry users ([bca1d9d](https://github.com/bcgov/cas-registration/commit/bca1d9d31a441127bef8f251eb608adb4be8767d))
- add earned credits email ([f484f33](https://github.com/bcgov/cas-registration/commit/f484f33795b2272412385ec8338ce7084f88be15))
- add invoice_generation_date field to compliance period models ([1aeb706](https://github.com/bcgov/cas-registration/commit/1aeb706408b69f0d7ffa845993363d9f75100b8c))
- add is_current_rate field and constraints to ElicensingInterestRate model ([fb2c554](https://github.com/bcgov/cas-registration/commit/fb2c554d70d5b8c1cb2faeb02b1bae63ea3bfac1))
- add tooltips and external link icons to penalties and interests links ([cf68a56](https://github.com/bcgov/cas-registration/commit/cf68a56383c57d1de3286ba1a8fbf80f869d4482))
- internal current reports grid ([71cd16d](https://github.com/bcgov/cas-registration/commit/71cd16de85dd6acaaf77174772f740714f144c57))
- send email to no oblig or credits operators ([b581e3a](https://github.com/bcgov/cas-registration/commit/b581e3aa6aef230b3920dcf559c593d50ecbb642))

## [3.17.1](https://github.com/bcgov/cas-registration/compare/v3.16.0...v3.17.1) (2025-08-27)

### Bug Fixes

- jinja template in dag can't directly use python var ([4af5950](https://github.com/bcgov/cas-registration/commit/4af59502261186df45e8407306db58ae65e65678))
- put api back into the middleware matcher ([18e19d7](https://github.com/bcgov/cas-registration/commit/18e19d7334d337a76f335f52738167ddc190ba9a))
- removing activities from operations doesn't remove them from facility reports ([1706799](https://github.com/bcgov/cas-registration/commit/17067991568090e0bc971aa18d892118ea95ec64))
- selected activities without emissions reports get deselected when creating a supplementary report ([86523df](https://github.com/bcgov/cas-registration/commit/86523df4e594dd52dec16e527280575a51bdfe70))
- timezone issue in task scheduler ([a2c37e4](https://github.com/bcgov/cas-registration/commit/a2c37e4cc7fe0e29311a47c76d3041be78ca7ff5))
- update outstanding balance calculation to support four decimal digits ([e7da6ee](https://github.com/bcgov/cas-registration/commit/e7da6ee23d4984b7756f37cd42a7fbaed685253b))

### Features

- implement automated process for refreshing obligation invoices and handling compliance updates ([469e00f](https://github.com/bcgov/cas-registration/commit/469e00f559062f920e0e0c92e0d8a4407ebbcc9f))
- implement dynamic breadcrumb titles with BreadcrumbContext provider ([2d6a490](https://github.com/bcgov/cas-registration/commit/2d6a490420b57807e8399ab39cf868574ca768a8))
- implement dynamic breadcrumb titles with BreadcrumbContext provider ([c788ac0](https://github.com/bcgov/cas-registration/commit/c788ac0c72011440f8eefdb394fb000a9f85c966))
- refresh all obligation invoices daily ([170dd47](https://github.com/bcgov/cas-registration/commit/170dd471b2c496c4a136ee4f69010fdbad93930c))

### Reverts

- Revert "feat: implement dynamic breadcrumb titles with BreadcrumbContext provider" ([ff3e864](https://github.com/bcgov/cas-registration/commit/ff3e864e6ba36baf8d7eae758f967f4e11412bed))

# [3.16.0](https://github.com/bcgov/cas-registration/compare/v3.15.0...v3.16.0) (2025-08-19)

### Bug Fixes

- correctly set actioncell text on compliance version status ([a618ddc](https://github.com/bcgov/cas-registration/commit/a618ddc4b863b77b802e35c7f4114825cfaf25ba))

### Features

- add task scheduling and retry functionality with models and services ([c8d5a2c](https://github.com/bcgov/cas-registration/commit/c8d5a2c6d0cd85e8c9afcbe7656ab8ba932bf165))
- past reports page ([4aecd81](https://github.com/bcgov/cas-registration/commit/4aecd81c9e1e845ec1f3082c06f4014cd65ef892))

# [3.15.0](https://github.com/bcgov/cas-registration/compare/v3.14.0...v3.15.0) (2025-08-15)

### Bug Fixes

- change date widget format to Mon DD, YYYY ([ba4cb3c](https://github.com/bcgov/cas-registration/commit/ba4cb3c0e0f6410576cb917b93632e1c969fffec))
- fix cas-bciers-dags timezone issue ([342edcb](https://github.com/bcgov/cas-registration/commit/342edcb67ed40933e77e47b3b022ebf979931d1a))
- handle penalty status resolution for both dict and object types ([cb221d9](https://github.com/bcgov/cas-registration/commit/cb221d95afd03060212d941928f06ed4089ed1f8))
- let operation name in compliance summary grid take from reporting rather than admin ([f3775d6](https://github.com/bcgov/cas-registration/commit/f3775d6fbf4aa31490c8a8251ebb764d1925d4dd))

### Features

- add internal compliance obligation review page ([a9716ee](https://github.com/bcgov/cas-registration/commit/a9716ee9059843914a199a7e583f840de8e75eff))
- conditionally show alert messages on the compliance summary page based on time and obligations ([6749c8b](https://github.com/bcgov/cas-registration/commit/6749c8b22c816944708c57c89b20fd6e142f36da))
- front end work for generating penalty invoices ([6f353b2](https://github.com/bcgov/cas-registration/commit/6f353b2b4dfe2fa45c03fdb1dfb620a96b26e0c2))
- implement DecreasedCreditHandler supplementary report functions ([6cca0d1](https://github.com/bcgov/cas-registration/commit/6cca0d123e9adaff32f4f07a757d717a0163b22c))
- implement handling for decreased excess emissions in supplementary reports ([fc91273](https://github.com/bcgov/cas-registration/commit/fc9127359335f4c4d97b578a2aa2dac6825ef117))
- implement penalty payment tracking and instructions download pages ([df55829](https://github.com/bcgov/cas-registration/commit/df55829be7556ff408cef82efa8682aa2b4a0155))
- manual entry of BCGHGID ([a7cf6d4](https://github.com/bcgov/cas-registration/commit/a7cf6d4aa7c10fe5a7a75f08e98fa78e8f67e2e3))

# [3.14.0](https://github.com/bcgov/cas-registration/compare/v3.12.0...v3.14.0) (2025-08-06)

### Bug Fixes

- fix navigation URLs for payment instructions and update tests ([48e758f](https://github.com/bcgov/cas-registration/commit/48e758f715677cac424d24d77613df625925265a))
- invoice amount should not add adjustments ([#3629](https://github.com/bcgov/cas-registration/issues/3629)) ([4e4feec](https://github.com/bcgov/cas-registration/commit/4e4feec3600e4d09c6f4e8800a0caf6afa9ba9e4))
- outstanding balance calculation after applying units ([b6fecdb](https://github.com/bcgov/cas-registration/commit/b6fecdb0df4bc5b87c1dbac916eef250528adc51))

### Features

- add BCCR project and issuance IDs for idempotency in earned credits ([8dd7d7f](https://github.com/bcgov/cas-registration/commit/8dd7d7f771e6c6bc9d0f578a1a3de360079d37fd))
- add template for automatic overdue penalty calculation and create review penalty summary page ([4cf95fc](https://github.com/bcgov/cas-registration/commit/4cf95fc495811bba2609794724e24022c9cb7775))
- display watermark for voided invoices ([b32e78d](https://github.com/bcgov/cas-registration/commit/b32e78d77ab157609249791a6987531be0df1edb))
- enhance earned credits flow with detailed status handling and display logic ([e6e3c75](https://github.com/bcgov/cas-registration/commit/e6e3c7580e96388bfc351a382e183b2002744a85))
- implement automatic overdue penalty calculation with payments and adjustments tracking ([2ded5dd](https://github.com/bcgov/cas-registration/commit/2ded5ddb1e5768ad77013c099390e33c97082b7c))

### Reverts

- Revert "temp: console.log to test service return" ([9a2e3b5](https://github.com/bcgov/cas-registration/commit/9a2e3b53e618fa738c9170de91545f0ef349915b))

# [3.13.0](https://github.com/bcgov/cas-registration/compare/v3.12.0...v3.13.0) (2025-07-30)

### Bug Fixes

- outstanding balance calculation after applying units ([b6fecdb](https://github.com/bcgov/cas-registration/commit/b6fecdb0df4bc5b87c1dbac916eef250528adc51))

### Features

- add BCCR project and issuance IDs for idempotency in earned credits ([8dd7d7f](https://github.com/bcgov/cas-registration/commit/8dd7d7f771e6c6bc9d0f578a1a3de360079d37fd))
- add template for automatic overdue penalty calculation and create review penalty summary page ([4cf95fc](https://github.com/bcgov/cas-registration/commit/4cf95fc495811bba2609794724e24022c9cb7775))
- enhance earned credits flow with detailed status handling and display logic ([e6e3c75](https://github.com/bcgov/cas-registration/commit/e6e3c7580e96388bfc351a382e183b2002744a85))
- implement automatic overdue penalty calculation with payments and adjustments tracking ([2ded5dd](https://github.com/bcgov/cas-registration/commit/2ded5ddb1e5768ad77013c099390e33c97082b7c))

### Reverts

- Revert "temp: console.log to test service return" ([9a2e3b5](https://github.com/bcgov/cas-registration/commit/9a2e3b53e618fa738c9170de91545f0ef349915b))

# [3.12.0](https://github.com/bcgov/cas-registration/compare/v3.11.0...v3.12.0) (2025-07-22)

### Features

- create service to reduce obligation and update elicensing data refresh service ([33bbca7](https://github.com/bcgov/cas-registration/commit/33bbca76b6a1595f665c7938d981bbc21601084c))
- set action cell to pending invoice creation if no invoice number ([2c5a5aa](https://github.com/bcgov/cas-registration/commit/2c5a5aa2e53358489cee54db79ce43247938a8bf))

# [3.11.0](https://github.com/bcgov/cas-registration/compare/v3.10.0...v3.11.0) (2025-07-18)

### Bug Fixes

- corrected typo in ReviewFacilitiesForm.tsx ([#3554](https://github.com/bcgov/cas-registration/issues/3554)) ([68e0de3](https://github.com/bcgov/cas-registration/commit/68e0de3bfa692d6eca35b10b922c540523bec4f2))
- if report submit has error, report does not submit ([74db33b](https://github.com/bcgov/cas-registration/commit/74db33baaa57b0df40e6e267dbcaf6eeae9d8969))
- when changing between existing operation reps, address fields now update successfully ([23c97b3](https://github.com/bcgov/cas-registration/commit/23c97b35fef0171d807c68f93329d18f17024a53))

### Features

- add supplementary_version_service to handle supplementary logic ([7ce38ad](https://github.com/bcgov/cas-registration/commit/7ce38ad51c19a7a55350a7395added274eb9116c))
- implement BCCR project creation endpoint ([60fc399](https://github.com/bcgov/cas-registration/commit/60fc3991f5a62600b7e684e044c7ce91fa7047cf))
- internal user can issue earned credits ([0104f37](https://github.com/bcgov/cas-registration/commit/0104f37ef30ddc9ec2e537f493d39fa6a4db2e7e))
- middleware to allow keycloak token rotation ([e0397c9](https://github.com/bcgov/cas-registration/commit/e0397c922810cde7e37da684848c422d8b7dbfde))
- update compliance action cell logic and navigation based on issuance status ([613359a](https://github.com/bcgov/cas-registration/commit/613359a1bd142eb6dc22074784d9fb16b573e6c3))
- user can archive contacts ([9e82be5](https://github.com/bcgov/cas-registration/commit/9e82be503c6dc92920e212abaa14bd024a238c43))

### Reverts

- Revert "chore: spec work that does not work" ([d93cd30](https://github.com/bcgov/cas-registration/commit/d93cd30026e7c9e44f834dfd72b14e316c2955be))
- Revert "chore: spec work, not working" ([f3698b9](https://github.com/bcgov/cas-registration/commit/f3698b9b9fe384ae83a098f1aaf8dc296e370efd))

# [3.10.0](https://github.com/bcgov/cas-registration/compare/v3.9.0...v3.10.0) (2025-07-07)

### Bug Fixes

- update CAS_PENDING role to include UPDATE operation ([668fde6](https://github.com/bcgov/cas-registration/commit/668fde695b0417f7a1a29fd72dcda511af6f854a))

### Features

- add bccr_subaccount_id field to compliance report model and tests ([75764c1](https://github.com/bcgov/cas-registration/commit/75764c14ce43c807791ba64474cedc1375ffe032))
- add Draft Supplementary Report status on FE ([c7a6105](https://github.com/bcgov/cas-registration/commit/c7a61055b93febff0dea20183f2822634319d554))
- add route to just view details with alert if compliance summary has no obligation or credit ([e5fbe82](https://github.com/bcgov/cas-registration/commit/e5fbe82bf0b8cb6b14b389b0dc8d0ae3414334eb))
- implement track status of issuance page for internal user ([b246327](https://github.com/bcgov/cas-registration/commit/b246327ef8b5685f4f0a7bc59fd8663b2a68e681))

# [3.9.0](https://github.com/bcgov/cas-registration/compare/v3.8.1...v3.9.0) (2025-06-26)

### Features

- add declined and changes required status for issuance requests ([d5c9c40](https://github.com/bcgov/cas-registration/commit/d5c9c40c87603a49891c281346cbde4ac284168a))
- add read-only mode to Review Credits Issuance Request and Review by Director pages ([4bc5761](https://github.com/bcgov/cas-registration/commit/4bc5761eb61ba3fd8083b5473c2f7cbccf504b86))
- add review and action ec request ([c12c7c3](https://github.com/bcgov/cas-registration/commit/c12c7c3bb80b5b47976e46c7e454d5ef4312fc3a))
- apply compliance units feature ([b783181](https://github.com/bcgov/cas-registration/commit/b78318108864be6dc61001f3a2d303b29debe0d5))
- connect invoiceID to download instructions and create service for it ([9fed3be](https://github.com/bcgov/cas-registration/commit/9fed3bec6d51c280f09d111c46928d2da87cc5d8))
- Create endpoint to grab actioned EC's compliance report version IDs and use it to dynamically change related action cell ([700a773](https://github.com/bcgov/cas-registration/commit/700a7737ea1d8c672ba9e2a01900bf9f8605001e))
- generate compliance invoiced pdf ([6b783fe](https://github.com/bcgov/cas-registration/commit/6b783fe05c8df694bd0c083e8f49eb239622431b))

## [3.8.1](https://github.com/bcgov/cas-registration/compare/v3.8.0...v3.8.1) (2025-06-19)

# [3.8.0](https://github.com/bcgov/cas-registration/compare/v3.7.0...v3.8.0) (2025-06-19)

### Bug Fixes

- improve canSubmit logic in ApplyComplianceUnitsComponent ([d87c1f8](https://github.com/bcgov/cas-registration/commit/d87c1f8b3981588faa26cd239760e91accc8805f))

### Features

- implement Apply Compliance Units feature with data models and UI components ([a6d0282](https://github.com/bcgov/cas-registration/commit/a6d02827d27111917043b9919cdb82cb870cdaff))

# [3.7.0](https://github.com/bcgov/cas-registration/compare/v3.6.0...v3.7.0) (2025-06-11)

### Features

- payment summary page ([2258e20](https://github.com/bcgov/cas-registration/commit/2258e20fe31d8081503200c985aa42709e5cc73b))

# [3.6.0](https://github.com/bcgov/cas-registration/compare/v3.5.0...v3.6.0) (2025-06-05)

### Bug Fixes

- default activities for facilities added on review page ([d0dfdef](https://github.com/bcgov/cas-registration/commit/d0dfdef53d24adc4cbb5e9739493c463a4f14d0d))

### Features

- add B.C. Carbon Registry links in issuance status components ([3406d8a](https://github.com/bcgov/cas-registration/commit/3406d8aefac1fcf93ce55c5007518b294f276ba8))

# [3.5.0](https://github.com/bcgov/cas-registration/compare/v3.4.1...v3.5.0) (2025-05-30)

### Bug Fixes

- reports with over 50 facilities won't see a final review page ([7d3fc09](https://github.com/bcgov/cas-registration/commit/7d3fc097536b17e416d2a873683d5d06f7b37727))
- triggers on more operations for report_versions ([ab96c88](https://github.com/bcgov/cas-registration/commit/ab96c880f56fc46ad50eb8f249f3ddeff8646ee0))

### Features

- add electricity transmission activity configs ([daef01f](https://github.com/bcgov/cas-registration/commit/daef01fe1d555a64edab303164b1e60cd50c4386))

## [3.4.1](https://github.com/bcgov/cas-registration/compare/v3.3.0...v3.4.1) (2025-05-29)

### Bug Fixes

- add SessionProvider Co-authored-by: Pierre Bastianelli Pierre.Bastianelli@gov.bc.ca ([ca2b054](https://github.com/bcgov/cas-registration/commit/ca2b054ae9fcfedcf30dc562408472ad53627bfc))
- adjust allocation validation for precision and consistency ([4db6db8](https://github.com/bcgov/cas-registration/commit/4db6db8aff4ae54e76fe29744013b4cd51871ae5))
- disable sticky sessions in k8s routes to even out load among pods ([edb3a0d](https://github.com/bcgov/cas-registration/commit/edb3a0de01f224b30072a0e893754dd0a25d106e))
- do not reapply rls operations unnecessarily on container startup ([6d2888e](https://github.com/bcgov/cas-registration/commit/6d2888ee27f63897a7a503032fd969d49b3e1453))
- rounding compliance numbers before saving ([72faee5](https://github.com/bcgov/cas-registration/commit/72faee5e308d098e36c7d876b8976d1d36bd0db6))

### Features

- add endpoint to get bccr account details ([99a80c4](https://github.com/bcgov/cas-registration/commit/99a80c4a8a587634dbd2ef16e7f505d488b2d950))

# [3.3.0](https://github.com/bcgov/cas-registration/compare/v3.2.1...v3.3.0) (2025-05-26)

### Bug Fixes

- allocated emissions to unregulated products are added only once to the reporting emissions total ([4708b17](https://github.com/bcgov/cas-registration/commit/4708b17c2bd7fd2aa84db7cb41a4bee3a0ce93da))
- getSession instead of refreshSession to avoid update() session failures ([5179655](https://github.com/bcgov/cas-registration/commit/5179655947322327331dc53ffb1b15976fe0209d))
- manually redirect after signout ([c47f951](https://github.com/bcgov/cas-registration/commit/c47f951b5acc6e69db7091994d1f28b66c033beb))
- user is not redirected to the logout screen after inactivity logout ([351131c](https://github.com/bcgov/cas-registration/commit/351131caa103040d024fed0457e120249790a4fb))

### Features

- 98 add monetary payments grid to compliance obligation ([#3272](https://github.com/bcgov/cas-registration/issues/3272)) ([2c16469](https://github.com/bcgov/cas-registration/commit/2c16469ad4b7064f3feaafa1e4936d3b08a8793e))
- internal page to list all attachments ([91f47b4](https://github.com/bcgov/cas-registration/commit/91f47b4789a157d5a4b195bdd6e5ddd526a78aca))

## [3.2.1](https://github.com/bcgov/cas-registration/compare/v3.2.0...v3.2.1) (2025-05-21)

### Bug Fixes

- Allow zeroes for numberfields ([5c4a700](https://github.com/bcgov/cas-registration/commit/5c4a7003cd406b81e968df1beebdeae15d2c6b75))
- automatic display of 4 decimal places ([b1d32e4](https://github.com/bcgov/cas-registration/commit/b1d32e4ec3cedad63d07308d5f2b2cf832881580))
- inject 'require' into for emission field in reporting activity forms ([2e30fea](https://github.com/bcgov/cas-registration/commit/2e30feadf5ca14014ad7328f94a14f6d03fc9d38))
- operation review page displays the last day of the reporting year ([06c7969](https://github.com/bcgov/cas-registration/commit/06c7969d95f93057f6e73de29bdb5821b1442519))

### Reverts

- Revert "chore: spec work on adding op rep error" ([e3dd6af](https://github.com/bcgov/cas-registration/commit/e3dd6af2fbbd342d3114899b335d4bb3061fb5a3))

# [3.2.0](https://github.com/bcgov/cas-registration/compare/v3.1.0...v3.2.0) (2025-05-14)

### Bug Fixes

- added forward-only prod data migration to remove old contacts as… ([#3344](https://github.com/bcgov/cas-registration/issues/3344)) ([4245d46](https://github.com/bcgov/cas-registration/commit/4245d469b36131f11bc0ddc458e66978bfedd1c3))
- Attempt to fix personResponsible page in dev by ensuring factory item for review page doesn't overwrite jsonSchema ([f35dbc9](https://github.com/bcgov/cas-registration/commit/f35dbc9e452110cb5a346365374d7c6f2cf9bdf7))
- disallow 'e' in number fields by separating text and number fields ([d6c0252](https://github.com/bcgov/cas-registration/commit/d6c0252a498c3fa7bc7fca14bfe41f3c3b347a73))
- handle null case for created_by_id in audit trigger function ([75ed518](https://github.com/bcgov/cas-registration/commit/75ed51810571d5a8267a163f2332dcc189d115e8))
- improve user context setup by resetting GUID and role for anonymous users ([fd94d63](https://github.com/bcgov/cas-registration/commit/fd94d6311b30bda99467f1b1d36b6008cce8e8fa))
- yaml indentation in backend env var template ([f0c045d](https://github.com/bcgov/cas-registration/commit/f0c045d9b7e0372b0768ef59f0d959e82289a708))

### Features

- add bccr api client ([85f1c24](https://github.com/bcgov/cas-registration/commit/85f1c24802772ad20d62391daffb493d845025bf))
- add save button to facility form ([031232c](https://github.com/bcgov/cas-registration/commit/031232cb811ea770cee80f6953a33dae328b2f5d))
- added signal for registration purspose change ([a220d3a](https://github.com/bcgov/cas-registration/commit/a220d3a474a481b51248b75b0bbd03f9ee760f7b))

# [3.1.0](https://github.com/bcgov/cas-registration/compare/v3.0.0...v3.1.0) (2025-05-05)

### Bug Fixes

- correct activities and regulated_products error message ([df812e4](https://github.com/bcgov/cas-registration/commit/df812e412a24bd37fb4f22d9374eceb6de23a6c4))

### Features

- add compliance dashboard tiles ([386ff41](https://github.com/bcgov/cas-registration/commit/386ff41e4f6a626584a60d3a22f3b5c1e40d28ab))
- add earned credits request ([70bb82a](https://github.com/bcgov/cas-registration/commit/70bb82a14391b950f3e942773ef1052e8e5c1984))
- Add tooltip, icon and new tab alert banner which also generalized reg new tab banner ([7657ee6](https://github.com/bcgov/cas-registration/commit/7657ee6118e7bbf3219659591803f7cf1fdec737))
- **compliance:** creates fee and invoice record in eLicensing ([#3119](https://github.com/bcgov/cas-registration/issues/3119)) ([83a473c](https://github.com/bcgov/cas-registration/commit/83a473c0ee355e16c9257aef685a64bf9d288801))
- Create help drawer menu component with links in the nav header ([a3e8cc8](https://github.com/bcgov/cas-registration/commit/a3e8cc803603077bb95a7cfafe3ad6bcaca68013))

# [3.0.0](https://github.com/bcgov/cas-registration/compare/v2.3.0...v3.0.0) (2025-04-22)

### Major change

- first version of reporting module is available

### Bug Fixes

- allow resubmitting a report after validation errors, for re-validation ([3962380](https://github.com/bcgov/cas-registration/commit/39623803d94495952b47ef052f08d65fc5f288d8))
- creating a user_operator contact only checks for duplication on email and operator id ([4e871eb](https://github.com/bcgov/cas-registration/commit/4e871eb9db0e75bb1c45fcc9210ff7722c8ae068))
- Emission allocation page allows saving without validation if methodology is not applicable ([f7c0a86](https://github.com/bcgov/cas-registration/commit/f7c0a86c4f0fcfe4c1d276f589f8575ba80ed487))
- error loading existing data into emission allocation form ([74520b3](https://github.com/bcgov/cas-registration/commit/74520b36387f935e2fa67af2ec79a2e7d29e0f39))
- fetch gasType objects on activity init & add to formContext ([462dab6](https://github.com/bcgov/cas-registration/commit/462dab6323dcda92ced17471e1b25c5eea075edf))
- remove related report_product data when a regulated_product is removed from a report_operation ([0f3beea](https://github.com/bcgov/cas-registration/commit/0f3beea46ca2e98434fd8525f3fe257281770471))
- source subtypes in other fugitive sources schema for o&g other than non compression ([1431735](https://github.com/bcgov/cas-registration/commit/1431735dafa4cb650813ed64384c517c7c33aece))

### Features

- add session timeout handling with logout warning modal ([35975c7](https://github.com/bcgov/cas-registration/commit/35975c756a29e9be7ae84440d043371b1e8ef857))
- uploaded attachments can be downloaded ([8c3a5a3](https://github.com/bcgov/cas-registration/commit/8c3a5a31f0bf067ac2b89934e74ae8a293dfe018))

# [2.3.0](https://github.com/bcgov/cas-registration/compare/v2.1.1...v2.3.0) (2025-04-11)

### Bug Fixes

- delete report data for removed activities ([4676d22](https://github.com/bcgov/cas-registration/commit/4676d22379b5c32b4960ee1e4f179955d6eea692))
- Fuel annual weighted average carbon content field for methodology Measured CC now has a unit of kg carbon/fuel units ([9ecf616](https://github.com/bcgov/cas-registration/commit/9ecf616b53afd19963c96b59359fd7b1dd52dd22))
- production_data api filters out unregulated products ([ce1f016](https://github.com/bcgov/cas-registration/commit/ce1f01674768c64a1ea0b7695fc38aab6f3e3652))
- save button now disabled on allocOfEmissions page w/ error & production data page methodology fixed ([c693f63](https://github.com/bcgov/cas-registration/commit/c693f63d04587bd7c9fc55d95c3ed62a8df8bf38))

### Features

- Add 'Not Applicable' dynamically to methodology if facility is small or medium by passing type to backend and form builder ([87bf3d3](https://github.com/bcgov/cas-registration/commit/87bf3d37f97959128d71a8b95f2b938c96d3db73))
- add unit GWh to electricity generation on additional reporting page ([5479080](https://github.com/bcgov/cas-registration/commit/5479080d0c5452e70f844d07dc974a5d36f0e677))
- add Weasy Print dependancies ([eee86d3](https://github.com/bcgov/cas-registration/commit/eee86d390155f4886ebf0840fda405d0ab0cebef))
- adding validators for operation and facility BORO ID and BCGHGID ([550c02d](https://github.com/bcgov/cas-registration/commit/550c02d914dc04de4c28cb2fe62d76b0f60cd446))
- authorize method accepts extra validation functions ([79d3bc6](https://github.com/bcgov/cas-registration/commit/79d3bc6fba051c620495b8c6e52b492750863157))
- cas_admins can manage internal users ([1102591](https://github.com/bcgov/cas-registration/commit/11025916daec451f11492fb4fed2ba25058a11ea))

### Reverts

- remove signal for checking document status ([3cf39dd](https://github.com/bcgov/cas-registration/commit/3cf39dd2e58e66d231251b53bda7b84ab01a51f3))

# [2.2.0](https://github.com/bcgov/cas-registration/compare/v2.1.1...v2.2.0) (2025-04-02)

### Bug Fixes

- delete report data for removed activities ([4676d22](https://github.com/bcgov/cas-registration/commit/4676d22379b5c32b4960ee1e4f179955d6eea692))

### Features

- authorize method accepts extra validation functions ([79d3bc6](https://github.com/bcgov/cas-registration/commit/79d3bc6fba051c620495b8c6e52b492750863157))

## [2.1.1](https://github.com/bcgov/cas-registration/compare/v2.0.1...v2.1.1) (2025-03-27)

# [2.1.0](https://github.com/bcgov/cas-registration/compare/v2.0.1...v2.1.0) (2025-03-27)

### Bug Fixes

- 422 on facilities form and not allowed to submit with 0 zero facilities ([eadfea3](https://github.com/bcgov/cas-registration/commit/eadfea3398108ee0d408cf596e22cc3390b9abf8))
- add gcp application credentials to cronjob ([af7beac](https://github.com/bcgov/cas-registration/commit/af7beacd51ddadfd9ee941b05f56d2ec15de7b0c))
- bypass audit column for FileStatus update ([75fce05](https://github.com/bcgov/cas-registration/commit/75fce05be75736534aae821d20bf5875d0d04eec))
- ensure file fetch works locally ([a11126a](https://github.com/bcgov/cas-registration/commit/a11126a0ae6b2f0078215062598a7d6ca859ce23))
- incorrect indent in helm chart causes error ([4d57489](https://github.com/bcgov/cas-registration/commit/4d57489c5de769c89d159f839a06bae359b5ab3d))
- new facility saves when there are existing facilities ([e95d2a7](https://github.com/bcgov/cas-registration/commit/e95d2a70476d3381aeed3f18509b007f31d7223b))
- only add source types from the formData to the query string ([c536373](https://github.com/bcgov/cas-registration/commit/c5363730fdce9e8b7c0620eeb9ef94c5051631b2))
- report submitted routing rule ([4ba58ea](https://github.com/bcgov/cas-registration/commit/4ba58eadea024631e505cb46c819806f34eac341))
- Revalidate activity form path after saving, fixing the necessity to refresh activity form and emission summary page on navigation ([385d91a](https://github.com/bcgov/cas-registration/commit/385d91a073d586d1b69fbb826522aa2c0d44723b))
- set status checking cronjob to once per 5 minutes ([c8e1c86](https://github.com/bcgov/cas-registration/commit/c8e1c86e7328342529142a22f3472e06d2242e92))

### Features

- add cronjob to check scanned documents every minute ([02c9283](https://github.com/bcgov/cas-registration/commit/02c92834704774e543a517fd11f22f11a8e75a31))
- add delete user operator endpoint and service method ([c7ea101](https://github.com/bcgov/cas-registration/commit/c7ea1015e0ffc192301c9988f1acab2fa2586fad))
- add multiple buckets and status to document model for malware scan ([c302471](https://github.com/bcgov/cas-registration/commit/c302471d2568aafe33ddc856653385cb22111ac0))
- creates a client in eLicensing when report is submitted ([#3036](https://github.com/bcgov/cas-registration/issues/3036)) ([84e3662](https://github.com/bcgov/cas-registration/commit/84e3662d2e1d88787e6c14e448b27cff8b684955))
- display message in file widget depending on file scan status ([d406417](https://github.com/bcgov/cas-registration/commit/d406417b1998af074acd5988da69e24defa8c5d6))
- frontend work for access request grid ([b31ef8a](https://github.com/bcgov/cas-registration/commit/b31ef8adbda87a98d298fb5e7f9ed70b8ea63cc2))
- set management to check scanner status ([6a2db86](https://github.com/bcgov/cas-registration/commit/6a2db86080d177903f9d449f75b84e411110c016))
- submitted report version form ([725fae5](https://github.com/bcgov/cas-registration/commit/725fae5fa00e19e3d98bd17667a1289ce1b12c32))
- supplementary report version ([75b8920](https://github.com/bcgov/cas-registration/commit/75b8920378c0f8f38f373d067217f83622f239a1))

### Reverts

- Revert "chore: set up mock data to reproduce bug" ([be63736](https://github.com/bcgov/cas-registration/commit/be637361e43b58b4f116b9a20f679179956eebc2))

## [2.0.1](https://github.com/bcgov/cas-registration/compare/v2.0.0...v2.0.1) (2025-03-17)

# [2.0.0](https://github.com/bcgov/cas-registration/compare/v1.24.0...v2.0.0) (2025-03-17)

### Bug Fixes

- resolve multiple operators in ninja schema ([4658fc5](https://github.com/bcgov/cas-registration/commit/4658fc5f44779de89d60b5ec32671b11fea5740f))

# [1.24.0](https://github.com/bcgov/cas-registration/compare/v1.23.1...v1.24.0) (2025-03-13)

### Bug Fixes

- correct my compliance link ([600d26b](https://github.com/bcgov/cas-registration/commit/600d26b8b49b07f784e542a876a2a040be82c1d5))
- existing contact options conditional handling in operation representative schema ([80c3bb0](https://github.com/bcgov/cas-registration/commit/80c3bb039fc1904935888dfa22e2b6b55983d09c))
- load_production_data to filter by report_version_id ([755477e](https://github.com/bcgov/cas-registration/commit/755477ee025a512e81125e0624ef819dea97f716))
- prevent creating duplicate contact when approving user request ([c0442d1](https://github.com/bcgov/cas-registration/commit/c0442d145624b4ce9793f165a191b99feba309aa))
- prevent processing when no uploads ([30a3a9f](https://github.com/bcgov/cas-registration/commit/30a3a9f99d5b6b8e24dcaca15feb3bc2502107c3))

### Features

- add action cell to compliance summary ([fced853](https://github.com/bcgov/cas-registration/commit/fced853a8fca7a0ef3ba1e4c10e44b20b8ebb393))
- add new user entries to fixtures for load testing ([a79b574](https://github.com/bcgov/cas-registration/commit/a79b574a18b62d3466fe1fc00676b0ddc2b1cf6b))
- add outstanding balance cell ([e7796fb](https://github.com/bcgov/cas-registration/commit/e7796fbb7d618f5dae1a3d582ebd36a6275e80ba))
- add registration backend load testing scripts ([34022a7](https://github.com/bcgov/cas-registration/commit/34022a70c26b953ae1a09454bf264a046be9f7cc))
- add woody biomass emission exception for pulp and paper ([53d301b](https://github.com/bcgov/cas-registration/commit/53d301b7b8cf40ddbb79f7784725b9cf19c08652))
- **compliance:** create Compliance Summary from submitted report and compliance summaries page ([#2811](https://github.com/bcgov/cas-registration/issues/2811)) ([976d583](https://github.com/bcgov/cas-registration/commit/976d5832c8ee8df71b2139efb993cce755084f5b))
- create contact record for user_operator during operator creation ([a64f096](https://github.com/bcgov/cas-registration/commit/a64f096f5ede229230b69859ad7a0c93f78344f2))
- move outstanding balance calculation to BE ([f82c430](https://github.com/bcgov/cas-registration/commit/f82c430fb43070aa47efcb9d692c468217797aad))

## [1.23.1](https://github.com/bcgov/cas-registration/compare/v1.23.0...v1.23.1) (2025-03-03)

# [1.23.0](https://github.com/bcgov/cas-registration/compare/v1.22.0...v1.23.0) (2025-02-28)

### Bug Fixes

- add CAS_PENDING role to app_role grants mapping ([1aedbbe](https://github.com/bcgov/cas-registration/commit/1aedbbea23122bd01b4380f57a0a42896a8ee17d))
- add serviceaccount to administration pod ([2364259](https://github.com/bcgov/cas-registration/commit/23642597117cb7915398fbaf1311badb00ac225c))
- bumps @octokit/request-error from 5.1.0 to 5.1.1 ([34ecad9](https://github.com/bcgov/cas-registration/commit/34ecad9b6c415aab3c55f39fb8be1819acb47026))
- revise formatting for partila template input parameters ([8fb4116](https://github.com/bcgov/cas-registration/commit/8fb411674552c482c84718c743b5961e22e0de80))
- roles now have access to the public schema, as this is where the triggers are set ([bd30910](https://github.com/bcgov/cas-registration/commit/bd309107ba28606e0add4836c96db2e2ddac1d9c))
- separate table and sequence privilege grants ([a4ddb2f](https://github.com/bcgov/cas-registration/commit/a4ddb2f4829d39530891c06fd863189459b8c3ae))
- use reporting_year to determine activity configurations ([c2d3af9](https://github.com/bcgov/cas-registration/commit/c2d3af9b1f9d1413a5c1b1e43ee72d654a292458))

### Features

- Add cement production reporting activity migration, data, and json ([5dd1f99](https://github.com/bcgov/cas-registration/commit/5dd1f99487652e1ea2d2bd5feae4f7bfdbb1b307))
- add compliance and payment summaries ([aed0298](https://github.com/bcgov/cas-registration/commit/aed029877b2b10b8987ef28e2a0797a5c516e523))
- allow changing registration purpose ([f78de1d](https://github.com/bcgov/cas-registration/commit/f78de1d6f868a3074ee9ef2ae643a4774c8d77a1))
- coal storage activity ([2180f01](https://github.com/bcgov/cas-registration/commit/2180f0187ae256a72635c44a993dbf47431b7654))
- fix carbon registry link ([c6a5c68](https://github.com/bcgov/cas-registration/commit/c6a5c6853a9195e7214d9790774a67740c3e71ba))
- fix to use defaultPageFactory ([e20a7fe](https://github.com/bcgov/cas-registration/commit/e20a7fe75e9d935fc60aef1cd51ba9371af4d225))
- lead production activity ([06d0d04](https://github.com/bcgov/cas-registration/commit/06d0d04833e7bd723a359aa2f74479007cf2bddc))
- lime manufacturing ([017635d](https://github.com/bcgov/cas-registration/commit/017635d8dc1c04c1a54ade9f063456f8a3de79e2))
- petroleum refining activity ([e6009f0](https://github.com/bcgov/cas-registration/commit/e6009f038a927de63393ae26fc69cb7195227e25))
- reporting RLS configs ([e66d021](https://github.com/bcgov/cas-registration/commit/e66d021545254eb94b7c17cfbba26d68d9b2c5e9))
- zinc production activity ([671c447](https://github.com/bcgov/cas-registration/commit/671c44725a20e86a4df76c46d37d1c6250d25177))
- zinc production activity ([a966be9](https://github.com/bcgov/cas-registration/commit/a966be9000dbcedef2941dc6047441e08cd8bbe6))

### Reverts

- Revert "chore: attempt at a modal widget" ([81ef2c7](https://github.com/bcgov/cas-registration/commit/81ef2c7c8f4f8493ac0f0094c2fdd578a7d5cf1f))

# [1.22.0](https://github.com/bcgov/cas-registration/compare/v1.21.0...v1.22.0) (2025-02-19)

### Bug Fixes

- bump @octokit/endpoint from 9.0.5 to 9.0.6 ([22be6f4](https://github.com/bcgov/cas-registration/commit/22be6f4597d2433b1b09845bb5290b30c2613cbe))
- bump @octokit/endpoint from 9.0.5 to 9.0.6 ([5743c13](https://github.com/bcgov/cas-registration/commit/5743c134024b3bbd5da94576e400b65e60d13c4c))
- bumps @octokit/request-error from 5.1.0 to 5.1.1 ([99bdf64](https://github.com/bcgov/cas-registration/commit/99bdf6473d3d747423fbd055c07d88defac82fae))
- capitalize Other in emission allocation model ([5c8777c](https://github.com/bcgov/cas-registration/commit/5c8777c276540e983f34d229cf197dab5f20868c))
- improve mobile fuel annual amount calculator to fix reporting form 0 issues ([0d9b77f](https://github.com/bcgov/cas-registration/commit/0d9b77f6f66024d5369cdfe125650ce9b5a59e1c))
- Update content text in external.json to use plural form of obligations ([85036ee](https://github.com/bcgov/cas-registration/commit/85036ee18ff3ab561b154b863030b8ead61e06a2))
- Wrap items in dropdowns for multiSelectWidget ([059fff2](https://github.com/bcgov/cas-registration/commit/059fff26d5390a07b4ad6040906b1873011159f5))

### Features

- add compliance summary layout ([db10053](https://github.com/bcgov/cas-registration/commit/db10053940cb3a747967c1593f34d043d3f24bdd))
- add config for og_extraction other than non-compression ([ab72dab](https://github.com/bcgov/cas-registration/commit/ab72dabdde86bdc552a5417e383906055fb2ac51))
- add configs & json schemas for og extraction non compression activity ([8c3fd65](https://github.com/bcgov/cas-registration/commit/8c3fd65d2e4cfaadcfbf49d6c9223935f3aceecb))
- add gpg ssh setup guide ([fa2f413](https://github.com/bcgov/cas-registration/commit/fa2f4135bc88af4036569173e05495b18affa409))
- add registration app grants ([1fdacd6](https://github.com/bcgov/cas-registration/commit/1fdacd6f8c752095a0b2d238d0a9400ac7543eeb))
- add rls as the metaclass and set role in the rls middleware ([0e9fcf2](https://github.com/bcgov/cas-registration/commit/0e9fcf2f0be302148dfb9c39df03f11a5794dc34))
- electricity gen activity ([7d65777](https://github.com/bcgov/cas-registration/commit/7d65777b841cc7e34d442918033853673f56950f))
- external user can select Registration Purpose\Electricity Import Operation ([f3758d2](https://github.com/bcgov/cas-registration/commit/f3758d2132decb405b798fa744505ea0520896f3))
- lng activity configuration ([4752698](https://github.com/bcgov/cas-registration/commit/47526983b1cd7166302c97e33aecc4efc76a4fe4))
- report version data is protected by trigger when version is submitted ([b2a7b2b](https://github.com/bcgov/cas-registration/commit/b2a7b2bccf9c98f105468449a1f933f85be6129b))
- update setup documentation ([248fa35](https://github.com/bcgov/cas-registration/commit/248fa35c033d04fd6f6a0dbc66c20751c2b116b9))

### Reverts

- Revert "chore: temp commit so cas users can see all admin requests" ([a57441c](https://github.com/bcgov/cas-registration/commit/a57441c34aa17f694c093a0a3fb46bf405ba60b2))

# [1.21.0](https://github.com/bcgov/cas-registration/compare/v1.20.0...v1.21.0) (2025-02-05)

### Bug Fixes

- Check if sourceMap contains more than 1 sourceType before submitting to fix activity save functionality ([65f6906](https://github.com/bcgov/cas-registration/commit/65f69060d70e9f5e2796309cf243fe02c0555097))
- ContactService.create_contact was being passed incorrect user_guid ([07ac03e](https://github.com/bcgov/cas-registration/commit/07ac03e9917e61169789b3f234b023df5c5994d1))
- Disable scrolling behavior on global form number inputs ([7e541a8](https://github.com/bcgov/cas-registration/commit/7e541a8af65ad87ada5eac913163f039dc2497a2))

### Features

- add triggers to timestamped model & remove set_create_or_update ([b896cfc](https://github.com/bcgov/cas-registration/commit/b896cfc6a207d4bed4b4308c647b60ab0bb6996e))
- Calculate annual fuel amount in Mobile Equipment activity ([49ea481](https://github.com/bcgov/cas-registration/commit/49ea481f8f827e8ff51d689a28f414d763e85cff))
- facility report table ([d288eab](https://github.com/bcgov/cas-registration/commit/d288eabd4f9efab7f09bfd9bff79d77e98cc1a26))
- report unit has a type to allow source-sub-type reporting ([6314ccd](https://github.com/bcgov/cas-registration/commit/6314ccd2ad176b46f671ded6472cb2a100c5de2e))
- report verification for LFO ([5cf16a4](https://github.com/bcgov/cas-registration/commit/5cf16a42d98c2c1fb7bae41c01d4294f601dbe87))

# [1.20.0](https://github.com/bcgov/cas-registration/compare/v1.19.0...v1.20.0) (2025-01-30)

### Features

- add rls app and middleware to set user guid ([1e468a5](https://github.com/bcgov/cas-registration/commit/1e468a53d1922dd7c33e6e1c92294bbded6dd284))
- final review page displays the report version data ([dc96a2b](https://github.com/bcgov/cas-registration/commit/dc96a2bd096936e04893224006da7b751ffd9b27))
- replace operation rep ([2366369](https://github.com/bcgov/cas-registration/commit/23663695c38c44e3438f5aedad4d1a75292f7e6d))
- update and delete transfer events ([bfc88d7](https://github.com/bcgov/cas-registration/commit/bfc88d7340a239a29d3b9471b317cc0a0f5ffb44))

# [1.19.0](https://github.com/bcgov/cas-registration/compare/v1.18.0...v1.19.0) (2025-01-22)

### Bug Fixes

- Add previously missed default emissions to alumina source types ([9568534](https://github.com/bcgov/cas-registration/commit/9568534f11ecb4940c550ab80b4df5760ace6630))
- Block start button from redirecting if async doesn't return operation number ([aa99553](https://github.com/bcgov/cas-registration/commit/aa99553c399ef3c6643aae5c4cad332ffed1da7b))
- filter out the Facilities crumb from the breadcrumb component and update tests ([a920690](https://github.com/bcgov/cas-registration/commit/a9206904d92adf9f7e9a645871728c9b4cf68b4c))

### Features

- api endpoint to change a report version's report type ([83ee6dd](https://github.com/bcgov/cas-registration/commit/83ee6ddf8cf7562caf99c112da061bb1336d1577))
- create external transfers pages ([42f138e](https://github.com/bcgov/cas-registration/commit/42f138e98d170f62852ce84689d622dc6a44c622))

# [1.18.0](https://github.com/bcgov/cas-registration/compare/v1.17.1...v1.18.0) (2025-01-14)

### Bug Fixes

- Add minimum to most number fields and functions to validate numbers in activityForm oneOf arrays ([5cc53e4](https://github.com/bcgov/cas-registration/commit/5cc53e4213eabe6a1b6b67b2dff2e525338251e0))
- populate anyOf only if we have options ([c71cc1f](https://github.com/bcgov/cas-registration/commit/c71cc1fb3c1590fdcf8b568acdb8908f1bc58e5b))
- replace , with & in sourceType join aggregation to build_schema to avoid undefined type ([58cee2b](https://github.com/bcgov/cas-registration/commit/58cee2b49e58b9bcba7a488b20a124b91607f759))
- update site visited logic for report verification page ([#2629](https://github.com/bcgov/cas-registration/issues/2629)) ([724ce1e](https://github.com/bcgov/cas-registration/commit/724ce1e46d09c23de9b352d99e018df7cbd844e6)), closes [/github.com/bcgov/cas-reporting/issues/199#issuecomment-2524359485](https://github.com//github.com/bcgov/cas-reporting/issues/199/issues/issuecomment-2524359485)
- users shouldn't be able to edit places assigned on the contacts form ([ec1e495](https://github.com/bcgov/cas-registration/commit/ec1e4959209afc18d139d4e7fa08079a1a9805b4))

### Features

- a wrapper component for a form with navigation ([fddfde9](https://github.com/bcgov/cas-registration/commit/fddfde94e0139153054dbd9a958e0b72f7ea15f3))
- Add status column to reporting operation table ([fbb011a](https://github.com/bcgov/cas-registration/commit/fbb011a17fb97a12a594ffc9f11faa3a05e9103b))
- modal on report type change ([feae9fd](https://github.com/bcgov/cas-registration/commit/feae9fdb83e11a8e25972c0fc0c2f5d7944c70b6))
- operations grid shows more details for BORO ID ([ba2d9ee](https://github.com/bcgov/cas-registration/commit/ba2d9eef881e3eaf400e51cfcf16e87ec38f3f45))
- small aggregate facility requires fewer fields ([459372c](https://github.com/bcgov/cas-registration/commit/459372c6530451b52f13762f4cb95da1b05bdff6))

## [1.17.1](https://github.com/bcgov/cas-registration/compare/v1.17.0...v1.17.1) (2025-01-02)

### Bug Fixes

- fix api docs endpoint ([6a8d77e](https://github.com/bcgov/cas-registration/commit/6a8d77ee4b55186aa3b4580e629664a9dc7b5eae))

# [1.17.0](https://github.com/bcgov/cas-registration/compare/v1.15.0...v1.17.0) (2024-12-18)

### Bug Fixes

- additional data nav buttons ([2676232](https://github.com/bcgov/cas-registration/commit/267623284e235fb01d7f79ae8234363d7aacaa11))
- crash on removing all items from a multiselect widget ([cd7004b](https://github.com/bcgov/cas-registration/commit/cd7004b802f6b052bef7d7fa59a5954d32447e76))
- Fix reporting step buttons on attachments and allocation pages ([d1097af](https://github.com/bcgov/cas-registration/commit/d1097af4de1516f7705810a33b2cbdf7a33c918b))
- formState is not persisted across activity pages ([d096887](https://github.com/bcgov/cas-registration/commit/d096887a021b4ae429da0a92eb280469feb8c7cd))
- minimum item count in products and activities for an operation ([0839662](https://github.com/bcgov/cas-registration/commit/08396624bbf4a85e1f535d90dcbaa53e6b71994b))
- skip zero eemission allocations + omit excluded emis from totals ([9494db4](https://github.com/bcgov/cas-registration/commit/9494db48cb1e15c884e1474ae112035ce45424cb))
- submit blocked when validation failed once ([5dbb0df](https://github.com/bcgov/cas-registration/commit/5dbb0dfb5e6f5ab76e1f4a19b3f368a5db860d82))

### Features

- a report cannot be submitted if the verification statement is missing ([bbdf2b3](https://github.com/bcgov/cas-registration/commit/bbdf2b3407ac98d9873dec5e0a2b5c9a99331e51))
- Add alumina production JSON Schemas and UISchemas + rebase/style/field type edits ([1e22802](https://github.com/bcgov/cas-registration/commit/1e22802c335feb738f1726895839800d92f1db9b))
- add compliance service to API to calculate data for compliance summary ([5a45ba2](https://github.com/bcgov/cas-registration/commit/5a45ba2f0876ce2342e469e1d489233ec3142911))
- Add reporting step buttons component for reporting forms, separating save and continue buttons ([da2b6ac](https://github.com/bcgov/cas-registration/commit/da2b6acdd617872378c925d613a5497d204a7cff))
- add transfer event feature ([2816b5d](https://github.com/bcgov/cas-registration/commit/2816b5db84ceb6a3c501d2b74902a0ede4d21e8a))
- allocation of emissions ([38aad11](https://github.com/bcgov/cas-registration/commit/38aad11f8b682992081f2d09a072c3669a1b9b5a))
- FE work for prime admin approval ([6012a4f](https://github.com/bcgov/cas-registration/commit/6012a4ff2236de7a26df4358771a1246195b7393))
- new page for final report review ([abf15f0](https://github.com/bcgov/cas-registration/commit/abf15f08ded8590c9d84bfefd535122a29b385d9))
- validation of verification statement for the attachments page ([9201a18](https://github.com/bcgov/cas-registration/commit/9201a187292127731252494719d690509d32e49c))

### Reverts

- Revert "test: v2 endpoint tests" ([505897a](https://github.com/bcgov/cas-registration/commit/505897af1a090d7a8115d445af738a31c0a3052d))

# [1.16.0](https://github.com/bcgov/cas-registration/compare/v1.15.0...v1.16.0) (2024-12-12)

### Bug Fixes

- additional data nav buttons ([2676232](https://github.com/bcgov/cas-registration/commit/267623284e235fb01d7f79ae8234363d7aacaa11))
- crash on removing all items from a multiselect widget ([cd7004b](https://github.com/bcgov/cas-registration/commit/cd7004b802f6b052bef7d7fa59a5954d32447e76))
- Fix reporting step buttons on attachments and allocation pages ([d1097af](https://github.com/bcgov/cas-registration/commit/d1097af4de1516f7705810a33b2cbdf7a33c918b))
- formState is not persisted across activity pages ([d096887](https://github.com/bcgov/cas-registration/commit/d096887a021b4ae429da0a92eb280469feb8c7cd))
- minimum item count in products and activities for an operation ([0839662](https://github.com/bcgov/cas-registration/commit/08396624bbf4a85e1f535d90dcbaa53e6b71994b))
- submit blocked when validation failed once ([5dbb0df](https://github.com/bcgov/cas-registration/commit/5dbb0dfb5e6f5ab76e1f4a19b3f368a5db860d82))

### Features

- Add alumina production JSON Schemas and UISchemas + rebase/style/field type edits ([1e22802](https://github.com/bcgov/cas-registration/commit/1e22802c335feb738f1726895839800d92f1db9b))
- Add reporting step buttons component for reporting forms, separating save and continue buttons ([da2b6ac](https://github.com/bcgov/cas-registration/commit/da2b6acdd617872378c925d613a5497d204a7cff))
- allocation of emissions ([38aad11](https://github.com/bcgov/cas-registration/commit/38aad11f8b682992081f2d09a072c3669a1b9b5a))
- new page for final report review ([abf15f0](https://github.com/bcgov/cas-registration/commit/abf15f08ded8590c9d84bfefd535122a29b385d9))

### Reverts

- Revert "test: v2 endpoint tests" ([505897a](https://github.com/bcgov/cas-registration/commit/505897af1a090d7a8115d445af738a31c0a3052d))

# [1.15.0](https://github.com/bcgov/cas-registration/compare/v1.14.0...v1.15.0) (2024-11-27)

### Features

- add snackbar to external user access grid ([d2cab09](https://github.com/bcgov/cas-registration/commit/d2cab092db3aee6bac98648f62118421a7a32fa7))
- attachments page with upload fields ([0cd5c45](https://github.com/bcgov/cas-registration/commit/0cd5c45261c46ad84571b16f1ffa778b33504b3c))
- internal users can view access requests ([7e3514d](https://github.com/bcgov/cas-registration/commit/7e3514dbcea2a9148f820205743d4899b35e8084))
- report verification ([b7314f3](https://github.com/bcgov/cas-registration/commit/b7314f3fca45700a46ed952650937e913383164d))
- units displayed on production-data form ([c8364bb](https://github.com/bcgov/cas-registration/commit/c8364bbcaf1b950da365969d97b1fb1042ea2e34))

# [1.14.0](https://github.com/bcgov/cas-registration/compare/v1.13.0...v1.14.0) (2024-11-15)

### Features

- add facility emission summary page ([11c314c](https://github.com/bcgov/cas-registration/commit/11c314c620bcbc8c4b8d02180451ba50dae519c9))
- add schemaspy.yaml to provide database schema documentation on main merge. ([570a811](https://github.com/bcgov/cas-registration/commit/570a811de4d65a1e588544e3aed4f6c3ce748082))
- add widget to remove operation rep to reg form ([8cadd8d](https://github.com/bcgov/cas-registration/commit/8cadd8d7cc62b030555c45290e96b221f8e8c4aa))
- internal users can view facility information ([99e64fa](https://github.com/bcgov/cas-registration/commit/99e64faf28b4749d6a5b3fbd4e0efe8cb95d6b61))
- serialize report activity into a dict ([1c95d64](https://github.com/bcgov/cas-registration/commit/1c95d64e2d9e69b73640724315e34134c6b49c8b))

# [1.13.0](https://github.com/bcgov/cas-registration/compare/v1.12.0...v1.13.0) (2024-11-06)

### Bug Fixes

- Add boolean option to allow deletion of first array field template item ([011f5bc](https://github.com/bcgov/cas-registration/commit/011f5bc7f05b616124a978beedf9d9031ecda59c))
- Add empty default so formdata on LFO array has initial section 2 validation ([ec45a45](https://github.com/bcgov/cas-registration/commit/ec45a45d5f78a39057c8d6070341d3f0d489aaa4))
- facility report cannot list products ([06b32b9](https://github.com/bcgov/cas-registration/commit/06b32b979cc68e347cb5a670c05a8a501e8d1be6))
- Set operation.opt_in to true when opted-in operation is selected ([354ef8e](https://github.com/bcgov/cas-registration/commit/354ef8e2e5d4c5d41f9857ef53569e20c7631535))

### Features

- [rebase] Integrate save_methodology func in save report activity file and add fk migration associated ([5756d2d](https://github.com/bcgov/cas-registration/commit/5756d2d8b310a835e9192fb42bed9a9646ca37dd))
- add operator details dashboard for internal users ([1190787](https://github.com/bcgov/cas-registration/commit/1190787e2edf640234bb655600a5d31e4a85c138))
- apply emission categories to emission records on save/update ([a6d92ce](https://github.com/bcgov/cas-registration/commit/a6d92ce124a866afd4ac02f4e34ef39831a461e6))
- Display opt-in information on operation details page if opted-in ([3456fc1](https://github.com/bcgov/cas-registration/commit/3456fc1ccad0f184e2555b5fe179f740466647ef))
- show BORO ID on operation form ([97aeac7](https://github.com/bcgov/cas-registration/commit/97aeac7493925155714cb5702d713a9667f28aee))

# [1.12.0](https://github.com/bcgov/cas-registration/compare/v1.11.0...v1.12.0) (2024-10-23)

### Bug Fixes

- activity form state should not persist when switching activities ([dfe9d21](https://github.com/bcgov/cas-registration/commit/dfe9d21038127c9c53210f6b5e52c56e84767585))
- fix operation registration back navigation ([711619e](https://github.com/bcgov/cas-registration/commit/711619ec5896e0ec07dc6ec5a3efcd24d5325f90))

### Features

- a service to save the activity report data ([853fc78](https://github.com/bcgov/cas-registration/commit/853fc788906ae5f2036b7bf740217a49c1d2c812))
- create internal operator detail page ([200073c](https://github.com/bcgov/cas-registration/commit/200073c4d062ed892da6a1d4a7ee96b67f600da6))
- external user can see operator's user access grid ([0f94f58](https://github.com/bcgov/cas-registration/commit/0f94f58ccfcb12c797fb49c7e9fb198e25ff0a42))
- generate acitivity task list ([5f5dad9](https://github.com/bcgov/cas-registration/commit/5f5dad9cee887079e94ac1a18cc74929114d3125))
- internal user can view an operation ([ef84308](https://github.com/bcgov/cas-registration/commit/ef84308b01a797adb0d5cb5716fcc0f6ca6c2761))
- registration info must be complete to change operation status ([1142789](https://github.com/bcgov/cas-registration/commit/1142789c0ce75b3eeacf864c074105468a64aac5))

# [1.11.0](https://github.com/bcgov/cas-registration/compare/v1.10.0...v1.11.0) (2024-10-08)

### Bug Fixes

- add build images to dashboard-e2e workflow needs ([b710e43](https://github.com/bcgov/cas-registration/commit/b710e43d5f1b87adb29d90217ef8c44c0789c155))
- facility information lfo form route change error ([bf3e440](https://github.com/bcgov/cas-registration/commit/bf3e440c7ef7c90cc8296f601abb80c49cf38133))
- multiselect minitems error ([e988c4c](https://github.com/bcgov/cas-registration/commit/e988c4cb5e3976478680f61ded721e4dfb681a6a))
- page is stuck on add mode after creating a contact ([0a2e828](https://github.com/bcgov/cas-registration/commit/0a2e82808aadddc23d2da89d7b0b160705e31546))
- playwright e2e html report uploads in ci ([10a58e7](https://github.com/bcgov/cas-registration/commit/10a58e73c0d9dd0d0019b68529ced9d358f69cec))
- Remove add facility button for SFO and include check on backed POST to ensure SFO has 1 facility ([c55fbbf](https://github.com/bcgov/cas-registration/commit/c55fbbfd12ba68cf8d12931678d113c076d1e4ef))

### Features

- add an operator ([d92c54b](https://github.com/bcgov/cas-registration/commit/d92c54b7279dfab17d927a3fe9888f9f6fa1d857))
- add frontend for pulp and paper activity ([1bde5d4](https://github.com/bcgov/cas-registration/commit/1bde5d4442e2c6334fe252404a3674b5083d9932))
- add places assigned to contact form ([ab12ccd](https://github.com/bcgov/cas-registration/commit/ab12ccd233fbd6b62f029879b69e9a01718082ca))
- Create inline array field template for well auth numbers ([3b62806](https://github.com/bcgov/cas-registration/commit/3b62806fd269906fe9a168163686c5fa135a0c1d))
- facility timeline shows in app grids ([1af7ab0](https://github.com/bcgov/cas-registration/commit/1af7ab046feb60af37bae5c90c934124cb29b6f1))
- GSC Non Compression Non Processing activity ([becd45e](https://github.com/bcgov/cas-registration/commit/becd45e4fc0fc2e3ae024fc42adfbc4884f54be6))
- reg workflow steps are conditional based on purpose ([d59514a](https://github.com/bcgov/cas-registration/commit/d59514ab7bdf0a12a967c4a855de8e2fbaa32277))
- retry owasp-zap on failure ([d21755b](https://github.com/bcgov/cas-registration/commit/d21755bb7821a2a9ea48ddaed5b918ccbb6c86e9))
- run all e2e tests on merge to develop/main ([d3daa6d](https://github.com/bcgov/cas-registration/commit/d3daa6d28c1f620230430bd48f9b85d90909efe1))
- Set up and display operators page, grid and data with routing for internal users ([12ff4c2](https://github.com/bcgov/cas-registration/commit/12ff4c23b2b859a312629585c1dd7a0012c2473a))
- step 1 of reg workflow ([3065d1a](https://github.com/bcgov/cas-registration/commit/3065d1ad9b9a931c03ae4091bbf1b27930d6959c))

### Reverts

- Revert "chore: attempt to remove dunders" ([8a09d6f](https://github.com/bcgov/cas-registration/commit/8a09d6fe9bd3cd02a3bd3acb55686ef8a73085a3))

# [1.10.0](https://github.com/bcgov/cas-registration/compare/v1.9.0...v1.10.0) (2024-09-04)

### Bug Fixes

- error when there are no table rows ([4a9daad](https://github.com/bcgov/cas-registration/commit/4a9daadc3be3cfef9aca33596bf879b63b5eaf48))

### Features

- add activity page for refinery fuel gas combustion ([ecca331](https://github.com/bcgov/cas-registration/commit/ecca331edaf5d89dae214c0a2a2ba6e6f28518ee))
- add frontend for carbonate use activity ([4b0e9ce](https://github.com/bcgov/cas-registration/commit/4b0e9ce574c6b4c21692df2ff61bfe0d3c82185d))
- add fuel combustion by mobile equipment activity page ([c9e081d](https://github.com/bcgov/cas-registration/commit/c9e081db418ab5b67392e2b49fe3bc546a1f74de))
- add operation registration submission step ([131688d](https://github.com/bcgov/cas-registration/commit/131688d9206fdf68da6bbbd6840bb252f1907ddd))
- add opted-in operation details ([bd154e6](https://github.com/bcgov/cas-registration/commit/bd154e6bceb2c1e45614450649d0cdc35fff26f6))
- add status and boro id columns to operation data grid ([c33ff53](https://github.com/bcgov/cas-registration/commit/c33ff531ac958fd5af95171594a3adde6c33b165))
- adding activity page ([01473f1](https://github.com/bcgov/cas-registration/commit/01473f1459e1ef4ddde35b7eb0b1bbd3cfa2b66d))
- create registration workflow step 1 form ([34c120d](https://github.com/bcgov/cas-registration/commit/34c120d30d516e9ca5f14d65462e64334f9cf7de))
- facility form edit ([b146059](https://github.com/bcgov/cas-registration/commit/b146059c53646871d4c571804f2e4203cb9ad121))
- select an operator ([62b74b8](https://github.com/bcgov/cas-registration/commit/62b74b83cf98d8c03bbb23d1070593cdbcf43c32))
- user can submit operation rep ([83bf007](https://github.com/bcgov/cas-registration/commit/83bf007754eab9e84112c3f408885381ecb22f97))

# [1.9.0](https://github.com/bcgov/cas-registration/compare/v1.8.0...v1.9.0) (2024-08-07)

### Features

- add due date to reporting dashboard ([ee5765a](https://github.com/bcgov/cas-registration/commit/ee5765ab6b6691ea568bea7bee8f3add8c3e8eba))

# [1.8.0](https://github.com/bcgov/cas-registration/compare/v1.7.0...v1.8.0) (2024-08-07)

### Bug Fixes

- don't truncate reporting year table on truncate_dev_data_tables call ([fc86ee3](https://github.com/bcgov/cas-registration/commit/fc86ee34ec04b9cb7a652617fed4a8804a66ce9c))

### Features

- [rebase] Add conditional starting_date field in db and Add Facility form ([81499d1](https://github.com/bcgov/cas-registration/commit/81499d1d2e8bd4152d24aaf814b53be837993dff))
- add ActivityForm component & gsc page ([0f6a60b](https://github.com/bcgov/cas-registration/commit/0f6a60b0088b332e6531eebb4fe51f40678bc204))

# [1.7.0](https://github.com/bcgov/cas-registration/compare/v1.6.0...v1.7.0) (2024-08-01)

### Bug Fixes

- build fails due to global vi ([34ae4bc](https://github.com/bcgov/cas-registration/commit/34ae4bcb070907efb27c2f97d034e2d6bd176eba))
- not showing facilities with end date ([5d80380](https://github.com/bcgov/cas-registration/commit/5d80380ff905958fd9a923fc8f58fc24a7d571f3))
- registration1 upload limit bug ([e09d658](https://github.com/bcgov/cas-registration/commit/e09d6586414428d98c737ac96c2aca92af499410))
- remove failing job ([66843fa](https://github.com/bcgov/cas-registration/commit/66843fa8a9cbe986764fb58acaad0417fa844bf6))
- replace hard-coded value in job with variable ([7d9948a](https://github.com/bcgov/cas-registration/commit/7d9948a44ce66e23ab94b8899e01455707a95651))
- use correct value in route ([e3c33d7](https://github.com/bcgov/cas-registration/commit/e3c33d792b67acee44009f41cf7edffcec2d0e49))

### Features

- [rebase 2] Configure COAM app for auth sharing + fix css and package json for coam ([f847da8](https://github.com/bcgov/cas-registration/commit/f847da8183d178b1518612957439a76a50caa5bf))
- add Actions column to Reporting Operations dashboard ([f363b00](https://github.com/bcgov/cas-registration/commit/f363b008d22e9a61ab82dd52e1eb22ec8af12402))
- add contact form ([94234bc](https://github.com/bcgov/cas-registration/commit/94234bcf713a46eb63f0eb8ba857b973fdb8eef9))
- add contact list endpoint and schema ([fc94d36](https://github.com/bcgov/cas-registration/commit/fc94d363f19f18b54e9a80ca63868b9c323af595))
- add current reporting year to operations page ([940bf10](https://github.com/bcgov/cas-registration/commit/940bf10788ff9d7602c54d6c66306d36cd3e42c4))
- add custom migrate command ([ba74a3c](https://github.com/bcgov/cas-registration/commit/ba74a3c4c7f6a92520d7ed1f344a6beb860b03a0))
- add date widget ([d9446fc](https://github.com/bcgov/cas-registration/commit/d9446fce91c6d34c399812800c176a22cc4f1d33))
- add facility form ([3e25578](https://github.com/bcgov/cas-registration/commit/3e255781d4414409624d9e5097ef27512bdc88da))
- add facility list endpoint and schema ([c35ef3c](https://github.com/bcgov/cas-registration/commit/c35ef3cfc6cb7ade552713b190234e7e21c6e224))
- add form builder API endpoint & service ([67764f8](https://github.com/bcgov/cas-registration/commit/67764f839cb94d3b77e8128459501d4037bf9af8))
- add helm chart for new bciers applications ([fa8623d](https://github.com/bcgov/cas-registration/commit/fa8623de372b4ae459a5fce1c5fc86e9d17b04f6))
- add notes component ([38f4df3](https://github.com/bcgov/cas-registration/commit/38f4df39028d7e8c8ee859e658911ac0452a249b))
- adding api route to start a report ([badf154](https://github.com/bcgov/cas-registration/commit/badf1547ddaa96419a53d15c55a1852753facd9e))
- api endpoint to serve reporting dashboard operation data ([087fc9b](https://github.com/bcgov/cas-registration/commit/087fc9b01643fe0f383e4d8922de31e250c093e0))
- Generate coam app with NX according to [#1755](https://github.com/bcgov/cas-registration/issues/1755) ([43a9585](https://github.com/bcgov/cas-registration/commit/43a9585215cb47412531d6e38b6b21da398ccb63))
- Nx app Administration ([cc186ec](https://github.com/bcgov/cas-registration/commit/cc186ec4e2b6249bd79cafa0ed83305911816581))
- nx apps auth sharing ([cb20139](https://github.com/bcgov/cas-registration/commit/cb201390e6125f936b55527f3e22c0b48fc647fe))
- report version model ([b994303](https://github.com/bcgov/cas-registration/commit/b99430329f594def81d4f76980d7a783ef20f3ff))
- update contact - backend work ([07d7e77](https://github.com/bcgov/cas-registration/commit/07d7e776a43d31d44787ce8cc46df0117e027bd9))
- update operator form ([bd50834](https://github.com/bcgov/cas-registration/commit/bd50834f3649e447f79dd51d4dd811539c2729cc))

# [1.6.0](https://github.com/bcgov/cas-registration/compare/v1.5.2...v1.6.0) (2024-06-10)

### Bug Fixes

- pre-commit ([b782037](https://github.com/bcgov/cas-registration/commit/b782037e83e6a56c18d43ba50f814b4eefd30a68))
- restore file ([acb9dc8](https://github.com/bcgov/cas-registration/commit/acb9dc8e36b039c655d32f7d8b09cf87da52514e))
- terraform job's template to be time-bound ([e3e1f2c](https://github.com/bcgov/cas-registration/commit/e3e1f2c249e994c3644c04463bd49e0e4c7d3311))

### Features

- /dashboard-data api tests ([9e97dfa](https://github.com/bcgov/cas-registration/commit/9e97dfae9838c9f799321a25ee982a2ecdafce98))
- add single step task list form ([9836b35](https://github.com/bcgov/cas-registration/commit/9836b35c005de4e02ced108895844af389ff5ce2))
- adding database models for reporting operation and facility information ([05cff42](https://github.com/bcgov/cas-registration/commit/05cff429c384cf40d5bbbade6b0b6546b7e72f20))
- dashboard tiles API ([98dd809](https://github.com/bcgov/cas-registration/commit/98dd8099db2451fd2aeff80a78e4cf6eeedd1e5d))

## [1.5.2](https://github.com/bcgov/cas-registration/compare/v1.5.1...v1.5.2) (2024-05-14)

### Bug Fixes

- add start target to registration ([a08388c](https://github.com/bcgov/cas-registration/commit/a08388cc905af555f00298ad2013993ddddd5563))
- eslint errors ([1612cf4](https://github.com/bcgov/cas-registration/commit/1612cf4925f803b69e40e30f6a3d95483387ff01))
- ignore lint error in rep placeholder page ([b5abda2](https://github.com/bcgov/cas-registration/commit/b5abda2c37de4afff79b87d59b212befb52631e8))
- inconsistent config between rep and reg ([6ffd125](https://github.com/bcgov/cas-registration/commit/6ffd125eb62ef9a150324eaece5e5ae516ecef8c))
- linting errors ([378f34a](https://github.com/bcgov/cas-registration/commit/378f34a49f46b45d2592f27a4e9d0448760301c8))
- remove legacy registration build ([3e9d9ff](https://github.com/bcgov/cas-registration/commit/3e9d9ffc94c072218a4c45507972da3726e7cc29))
- remove vistigial asdf .tool-versions ([c231e71](https://github.com/bcgov/cas-registration/commit/c231e711a68b8ff5fc41884e2d221d42ab3b8051))
- remove vistigial pre-Nx package files ([4c3ff4b](https://github.com/bcgov/cas-registration/commit/4c3ff4b358d8e024e55796f28854c327060fd8e7))
- use --immutable flag in dockerfiles ([90cc2ea](https://github.com/bcgov/cas-registration/commit/90cc2eafa4ac0eda06b1dd328e33b868c316335a))
- use nx's testing command ([04eb791](https://github.com/bcgov/cas-registration/commit/04eb791698ddb09ec5423bd6802040f5838c7b5b))
- use pre-monorepo configs (no [@nx](https://github.com/nx) lint-conifg) ([a7fcc8b](https://github.com/bcgov/cas-registration/commit/a7fcc8b1ac2d95320ac9eb4b22b93dfa614f8f01))
- use proper directory and --immutable flag ([e0ae0d8](https://github.com/bcgov/cas-registration/commit/e0ae0d8b1c55314c25d4926dbed7526170444ce3))

## [1.5.1](https://github.com/bcgov/cas-registration/compare/v1.5.0...v1.5.1) (2024-05-02)

### Bug Fixes

- fix django sentry when not passing `DEBUG` env variable ([ed57157](https://github.com/bcgov/cas-registration/commit/ed57157fd55531a505673746a7c687223ec86eff))

### Reverts

- Revert "chore: temp commit to test pre-commit" ([947eb69](https://github.com/bcgov/cas-registration/commit/947eb6935174d2c16a4c0562368fa5ff1605b883))

# [1.5.0](https://github.com/bcgov/cas-registration/compare/v1.4.0...v1.5.0) (2024-04-30)

### Bug Fixes

- add operations filtering to industry user query ([3d13f2c](https://github.com/bcgov/cas-registration/commit/3d13f2cc573a6b3792d7755de1c4d4036ab9a988))
- fix passing redundant arg to `file_to_data_url` function ([c164baf](https://github.com/bcgov/cas-registration/commit/c164baf921363c6d98bb0f1548a5f26bf1596baf))
- row count for non server paginated datagrids ([4d18ac4](https://github.com/bcgov/cas-registration/commit/4d18ac4a3e144e6c60fa0e9d8ef253abbbc0dbdb))

### Features

- check required field value ([a944a7d](https://github.com/bcgov/cas-registration/commit/a944a7de8de12a2c2acd97f4868d4e246df7bb12))
- send new operator and access request email ([589dcb3](https://github.com/bcgov/cas-registration/commit/589dcb365ee9e80e4c7318cd0cf07d549dea9639))

## [1.4.1](https://github.com/bcgov/cas-registration/compare/v1.4.0...v1.4.1) (2024-04-24)

### Bug Fixes

- add operations filtering to industry user query ([3d13f2c](https://github.com/bcgov/cas-registration/commit/3d13f2cc573a6b3792d7755de1c4d4036ab9a988))
- row count for non server paginated datagrids ([4d18ac4](https://github.com/bcgov/cas-registration/commit/4d18ac4a3e144e6c60fa0e9d8ef253abbbc0dbdb))

# [1.4.0](https://github.com/bcgov/cas-registration/compare/v1.3.0...v1.4.0) (2024-04-23)

### Bug Fixes

- decline all user_operators tied to operator ([a45f6d5](https://github.com/bcgov/cas-registration/commit/a45f6d535747c421485fb741468817e17adc552b))
- enable experimental aria v7 feature in mui datagrid ([846b584](https://github.com/bcgov/cas-registration/commit/846b584841b7fe72b4d760597659d914de878cca))
- fix is-approved-admin-user-operator endpoint ([31359e3](https://github.com/bcgov/cas-registration/commit/31359e387817962949de6b9278e4f9687a3ab8be))
- install yarn dependencies in github actions if cache doesn't exist ([9392ff3](https://github.com/bcgov/cas-registration/commit/9392ff3540072228347f9a900f7ac212322fe563))
- owasp zap docker image ([d0c79fb](https://github.com/bcgov/cas-registration/commit/d0c79fb6e03153ee2842942f69653c51da9efcb7))

### Features

- add accessibility tests ([0b930d2](https://github.com/bcgov/cas-registration/commit/0b930d2ad07ab4928b76ea544d9aebf1082e877d))
- add common app files and configs ([22479ad](https://github.com/bcgov/cas-registration/commit/22479ad6be50ae0805484a9da93f9046361d40d1))
- send access request email for operator with admin ([496e775](https://github.com/bcgov/cas-registration/commit/496e775a4cdb2103ff0c51a101e560308f899962))

# [1.3.0](https://github.com/bcgov/cas-registration/compare/v1.2.3...v1.3.0) (2024-04-11)

### Bug Fixes

- change version compatability for vite to match vitest ([41326a2](https://github.com/bcgov/cas-registration/commit/41326a2cff82717f0b7140ccabe0b8c848922bbc))
- force nx to build each time ([1df9e56](https://github.com/bcgov/cas-registration/commit/1df9e5614b29a5560748ae7b50771830ff7eba57))
- global vi not being recognized by eslint/ts ([bf1b674](https://github.com/bcgov/cas-registration/commit/bf1b6746bdcc6d0ca605a47581c44ec3be4bcff8))
- next css not working without id ([c43398b](https://github.com/bcgov/cas-registration/commit/c43398b510735349928e3043f32b8ad6ae5c0099))
- remove testing branch from workflow ([9fdddfd](https://github.com/bcgov/cas-registration/commit/9fdddfde8a0e561f120806882884fa220adc55ea))
- shorten service name ([f0524d1](https://github.com/bcgov/cas-registration/commit/f0524d1fbbfdd0897da2655c3b0d375087df233f))
- test failing due to float in place of int ([551f0eb](https://github.com/bcgov/cas-registration/commit/551f0eb885f8597088d7e3f8ab3bb20a15b82044))
- test failing due to missing prop/child ([f224ee5](https://github.com/bcgov/cas-registration/commit/f224ee5a423a793ab989a1fb50aba27a1cf4fae8))
- update config to handle depricated key ([0ea4380](https://github.com/bcgov/cas-registration/commit/0ea43803c49a5ece55124961ed69c4df6e381ee5))
- use only named exports for components ([8af6986](https://github.com/bcgov/cas-registration/commit/8af698614d934dd1d753aa05b75256b8a1bacafc))
- vitest CJS depricatation ([b7dcae1](https://github.com/bcgov/cas-registration/commit/b7dcae11b8163f66fec4e8ae4ef092320b79de1f))

### Features

- add Nx project reporting app and shared_components placeholders ([07a5147](https://github.com/bcgov/cas-registration/commit/07a514707b50f3730a9ad52cb285600e8fba3c38))
- add Nx project reporting app and shared_components placeholders ([cfc8043](https://github.com/bcgov/cas-registration/commit/cfc80435f439e46df1aa2b320f1e52fb1ea2ac17))
- add tailwindcss config to monorepo ([bc4cf11](https://github.com/bcgov/cas-registration/commit/bc4cf11c6c129d0e1aaf22dfa98c229066ec7032))
- main page with BC headers ([4089161](https://github.com/bcgov/cas-registration/commit/408916149b22b724d63792b2219d3cb4bd455734))
- middleware to redirect auth and non-auth pages ([9a1e5d4](https://github.com/bcgov/cas-registration/commit/9a1e5d401d335d322910d2c802da2279ba8c2e1e))

## [1.2.3](https://github.com/bcgov/cas-registration/compare/v1.2.2...v1.2.3) (2024-04-10)

### Bug Fixes

- cas_pending login ([55d0265](https://github.com/bcgov/cas-registration/commit/55d02653c975bd586243b5c523c737922f234b09))
- click submit ([c95f309](https://github.com/bcgov/cas-registration/commit/c95f309c28c78d94e4b4c34d23f3618a29ec3c8e))
- happo Add a new operator ([7554566](https://github.com/bcgov/cas-registration/commit/75545661fa2209742a14d2160c6ef9afcca0012d))
- happo Add a new operator\default ([007e0f2](https://github.com/bcgov/cas-registration/commit/007e0f2cf7d49b8152672d46098047a4f6bd965f))
- happo create a new operator ([cfc8fa1](https://github.com/bcgov/cas-registration/commit/cfc8fa17bfb73d12ef2bf30bec10c66beaa85ff2))
- run e2e report always ([60c787e](https://github.com/bcgov/cas-registration/commit/60c787e96a1e108cf1356c82b4357eeb5abc5214))

## [1.2.2](https://github.com/bcgov/cas-registration/compare/v1.2.0...v1.2.2) (2024-04-04)

### Bug Fixes

- set user audit columns for documents ([570f6d8](https://github.com/bcgov/cas-registration/commit/570f6d8a3bd0e1b2c1a06958bdb3cefb2e8964ca))

## [1.2.1](https://github.com/bcgov/cas-registration/compare/v1.2.0...v1.2.1) (2024-04-03)

### Bug Fixes

- set user audit columns for documents ([570f6d8](https://github.com/bcgov/cas-registration/commit/570f6d8a3bd0e1b2c1a06958bdb3cefb2e8964ca))

# [1.2.0](https://github.com/bcgov/cas-registration/compare/v1.0.0...v1.2.0) (2024-03-20)

### Bug Fixes

- e2e dashboard screenshot diffs due to role difference ([d975c4d](https://github.com/bcgov/cas-registration/commit/d975c4d7d6e0a0db2b2b72d11c74146b819d7720))
- hide prime admin review when operator is declined ([e4079f4](https://github.com/bcgov/cas-registration/commit/e4079f4fbb4f78776124b109505876faf81a4bd2))
- industry user review uuid ([657e1a3](https://github.com/bcgov/cas-registration/commit/657e1a31cf7102be20749df45e8fd295510fc66c))
- phone widget lockout error ([9dd2982](https://github.com/bcgov/cas-registration/commit/9dd29828ae6e37c183f32edec2e2ef51793a0904))
- store the state to prevent losing it when switching tabs ([2e8a25b](https://github.com/bcgov/cas-registration/commit/2e8a25b80810108947dc99e7f0a176be87f9685b))

### Features

- add carbon tax exemption link ([3b21fe5](https://github.com/bcgov/cas-registration/commit/3b21fe5ce173ab7663dce6c1a7cd613c4703fe0c))
- add db setup for IO ([a02aa75](https://github.com/bcgov/cas-registration/commit/a02aa75a889cc37d88c44692117491dfa105ec1e))
- add happo e2e finalize job ([c1b1f63](https://github.com/bcgov/cas-registration/commit/c1b1f63fa19d0bca29e9953873f565d322d58a84))
- breadcrumb UUID transforms to text ([ad7c00f](https://github.com/bcgov/cas-registration/commit/ad7c00ffd773dc34f15ece2c6e09319296ce5f95))
- configure session maxAge ([b348fe1](https://github.com/bcgov/cas-registration/commit/b348fe175f2cf948225d9da4f5e423df30a1adc0))
- e2e ci cache ([d18e0df](https://github.com/bcgov/cas-registration/commit/d18e0dfca0a7dde20d169a0f17d36944ec2fdebc))
- home route test ([f3470b2](https://github.com/bcgov/cas-registration/commit/f3470b2b2437a34c34b2f2422c23ff43fcba88f8))
- replace uuid with user_friendly_id in user operator datagrid ([a648ff1](https://github.com/bcgov/cas-registration/commit/a648ff1776768ab67437c9d7accfff09825290da))
- setup happo ([f0b5c6e](https://github.com/bcgov/cas-registration/commit/f0b5c6ec91d81880c4f25726daf1736e37b97847))

# [1.1.0](https://github.com/bcgov/cas-registration/compare/v1.0.0...v1.1.0) (2024-03-12)

### Bug Fixes

- flaky profile update test ([f9d8218](https://github.com/bcgov/cas-registration/commit/f9d821868e26a214a5016dec274d9f578f9a65c0))
- store the state to prevent loosing it when switching tabs ([2e8a25b](https://github.com/bcgov/cas-registration/commit/2e8a25b80810108947dc99e7f0a176be87f9685b))

### Features

- add db setup for IO ([a02aa75](https://github.com/bcgov/cas-registration/commit/a02aa75a889cc37d88c44692117491dfa105ec1e))
- add not-found selector ([008b0e7](https://github.com/bcgov/cas-registration/commit/008b0e7a7a338dc7093fc7275b24ecca193128c2))
- breadcrumb UUID transforms to text ([ad7c00f](https://github.com/bcgov/cas-registration/commit/ad7c00ffd773dc34f15ece2c6e09319296ce5f95))
- home route test ([f3470b2](https://github.com/bcgov/cas-registration/commit/f3470b2b2437a34c34b2f2422c23ff43fcba88f8))
- route access by role ([3e174e2](https://github.com/bcgov/cas-registration/commit/3e174e237dca6133530883615f2b8b0879c23197))
- route for new user ([526a6f0](https://github.com/bcgov/cas-registration/commit/526a6f07a466e3e2fe97a6912b3da0b196bbd44f))
- select operator breadcrumb title ([1489789](https://github.com/bcgov/cas-registration/commit/14897899371878da22ce614888db9822586f9412))
- select operator title ([edf6f06](https://github.com/bcgov/cas-registration/commit/edf6f06261d944fcb5b368ec97d668a320ba0f06))

# [1.0.0](https://github.com/bcgov/cas-registration/compare/v0.1.1-beta-7...v1.0.0) (2024-02-29)

### Bug Fixes

- add error message for statutory declaration field ([8cf1007](https://github.com/bcgov/cas-registration/commit/8cf1007c443fb1791fcf5c6d9714048250e4aaf6))
- adjust role assignment for approved user operators ([60d8cde](https://github.com/bcgov/cas-registration/commit/60d8cdeac85abc108d97d22283a113e096429f51))
- auth token refresh ([669cb03](https://github.com/bcgov/cas-registration/commit/669cb030a08440dcfbe614d3d221f677f65e559e))
- dashboard tiles responsive width ([12796f5](https://github.com/bcgov/cas-registration/commit/12796f55f8c8ad05edfede86ad2d7ac9ec47dc23))
- Declined user_operator records do not block subsequent requests ([e7435ce](https://github.com/bcgov/cas-registration/commit/e7435ce72c189cbbb4c73bc94b4feb96d2e5da49))
- disable submit only on loading ([1902fdc](https://github.com/bcgov/cas-registration/commit/1902fdcd39251d016a4b40fbf6094bdc9aad2268))
- display changes requested section ([b36fbb4](https://github.com/bcgov/cas-registration/commit/b36fbb4ee1b2b28bc520f5cd9ba0cd848a98ec73))
- fix authorize definition causing incorrect declined message ([40b4ce0](https://github.com/bcgov/cas-registration/commit/40b4ce0b58214abe2897d7cbc3e2d4f87152fcd2))
- fix issue not showing api errors on the form ([ef35098](https://github.com/bcgov/cas-registration/commit/ef35098ceba28f9d4f81afe1c38f99e2fed95151))
- global db setup for auth roles ([8ae016c](https://github.com/bcgov/cas-registration/commit/8ae016c6f1c977effd0a9712c89854e41929f3ac))
- hide parent operator button if form is disabled ([05ffbca](https://github.com/bcgov/cas-registration/commit/05ffbcac214285213aca67c99e379ca04891d9cf))
- k6 params error ([b00bb72](https://github.com/bcgov/cas-registration/commit/b00bb72fb48103ee7b69bf0b839aab3087df309a))
- mui data grid needs id ([172af01](https://github.com/bcgov/cas-registration/commit/172af0123a8fcf8f55907779ffa5a636dac37675))
- next auth signOut ([96e3ac9](https://github.com/bcgov/cas-registration/commit/96e3ac9d4468066ba01f0d0a6f4c25984be076f7))
- nextauth ([831b340](https://github.com/bcgov/cas-registration/commit/831b34004b8f3c04c482f13b473a489f0043c567))
- operator search results order and text alignment ([1506e2c](https://github.com/bcgov/cas-registration/commit/1506e2c9a68b82812c526fdd55c8c871d2322cb4))
- pass empty string for null bcghg id field ([be1d55c](https://github.com/bcgov/cas-registration/commit/be1d55cd6185d381327381002e7e7775f8ee06b2))
- profile all roles ([177dc21](https://github.com/bcgov/cas-registration/commit/177dc210216408f21c6d5103a9e1a14590683bc7))
- redirect select operator based on operator status ([a47e787](https://github.com/bcgov/cas-registration/commit/a47e787bcc20865cc4fa21babbb73224e917da46))
- remove GHG emission report boolean section ([5c2123a](https://github.com/bcgov/cas-registration/commit/5c2123a1809b3aee6bb4327eca0255ab0fc7497c))
- set operations table timezone ([c091556](https://github.com/bcgov/cas-registration/commit/c0915561e1f4013782c78b1371e599e4aab7a12f))
- set operations table timezone ([14af261](https://github.com/bcgov/cas-registration/commit/14af2616bf01d83f1a1ce14649db899c978f134e))
- the PUT endpoint for updating an operator is restricted to admins ([26511ab](https://github.com/bcgov/cas-registration/commit/26511ab12ca636dbc491b9d46aef8c7d5d2f0f79))
- Tile logic fixed so blank dashboard is not seen when operator is in draft state ([344a06c](https://github.com/bcgov/cas-registration/commit/344a06c2af671b659f03e7a2a370503b19854990))
- typo ([336b856](https://github.com/bcgov/cas-registration/commit/336b85684eff8c89a3dacbf7e240c6e2bad81433))
- update error message when declining prime admins ([4d40e3a](https://github.com/bcgov/cas-registration/commit/4d40e3aa7d5fc62bc9eb5a7b1d222ec163afb477))
- use permenant redirect function instead of redirect ([e4b4322](https://github.com/bcgov/cas-registration/commit/e4b4322217a5e607592b56e870ac1b5bf1f719f4))

### Features

- add icons to dashboard tiles ([6584cec](https://github.com/bcgov/cas-registration/commit/6584cec8d358f17a5949215ca4a3062bd55fc36c))
- add missing urls to home page ([d7b4151](https://github.com/bcgov/cas-registration/commit/d7b41519a7fac853a33b8d4706d74af77f4bc5c6))
- add notification icon to dashboard tiles ([38a4e48](https://github.com/bcgov/cas-registration/commit/38a4e48efd88624bede291b702976c4a8baa94f3))
- e2e test for dashboard tiles ([2fba2cc](https://github.com/bcgov/cas-registration/commit/2fba2cc3caec21634b9929e0f65fecb96c443d87))
- k6 frontend tests basic setup ([dbc583e](https://github.com/bcgov/cas-registration/commit/dbc583e88b92a68ee9d898ff45ab9bbec152d300))
- notification tile font is bold ([40045ed](https://github.com/bcgov/cas-registration/commit/40045edab95651d5dcd3a503f2847933336daffd))
- profile page all roles ([9089794](https://github.com/bcgov/cas-registration/commit/9089794271e28785366fe0828fde6e11143990ae))
- redirect user operators with a draft operator to form ([edeb152](https://github.com/bcgov/cas-registration/commit/edeb152e1eb90dbc47d723de866bea07d88b0b0c))

### Reverts

- Revert "chore: 2nd temp testing" ([4e5770b](https://github.com/bcgov/cas-registration/commit/4e5770b8bb7fca388b7dda6ab675125d1bfad33d))
- Revert "chore: temp testing commit" ([09cf1d9](https://github.com/bcgov/cas-registration/commit/09cf1d9d4581a48ff442d538245f5b187cc976dd))

## [0.1.1-beta-7](https://github.com/bcgov/cas-registration/compare/v0.1.1-beta-6...v0.1.1-beta-7) (2024-02-15)

### Bug Fixes

- add operator form draft status ([7c0e1e0](https://github.com/bcgov/cas-registration/commit/7c0e1e0020f8c2756d9340ffb6f71a7232a7802a))
- empty string causing url widget validation to trigger ([015713f](https://github.com/bcgov/cas-registration/commit/015713f943bc857be34f01ccf32cfdf7e8cd68bf))
- exclude operators that have an approved admin ([f5b8a7c](https://github.com/bcgov/cas-registration/commit/f5b8a7cdbd4bda784d5fa9b5185598576bbd985d))
- lines-between-class-members ([34372a2](https://github.com/bcgov/cas-registration/commit/34372a283e651a3b896d93979f2b6191c18267b9))
- operations dashboard link ([28eae32](https://github.com/bcgov/cas-registration/commit/28eae32a7e6aee0ff4130cd5d4921bef36ca6b23))
- operator_mailing_address_id ([a09229e](https://github.com/bcgov/cas-registration/commit/a09229efa72667a08ddfbec8830623c9cb27fc9a))
- remove use effect from url widget ([a6a8887](https://github.com/bcgov/cas-registration/commit/a6a8887a7ec5a636b9779cccc54ecb48567bcf08))
- review component alert message display ([b33979d](https://github.com/bcgov/cas-registration/commit/b33979d7348b18ba423323d4f5d5ecc4d5d7d4ec))
- update user operator fixtures ([e812306](https://github.com/bcgov/cas-registration/commit/e812306473ef20ec63ec41b40fa3701f5f4158c8))
- user operator out schema ([681df7c](https://github.com/bcgov/cas-registration/commit/681df7cf805f12c7befcd187f48ae6c09c6445c6))

### Features

- add bceid business name to user operator user info ([2c23df8](https://github.com/bcgov/cas-registration/commit/2c23df8b4fa2a0da25efb8ae31c647b3cf68874f))
- exclude approved user operators from internal dashboard ([f85bd19](https://github.com/bcgov/cas-registration/commit/f85bd19b49ee33f9c113dbe24ea39c96072ea2ac))
- expand user operator accordions that need review ([e6e5909](https://github.com/bcgov/cas-registration/commit/e6e5909f54c286e4bc55fffcc7050af0a31f76a2))
- reset prime admin review on new operator approval ([c0ca365](https://github.com/bcgov/cas-registration/commit/c0ca36556f73ef6f9f487a6bdf0a7437fba8c9fa))
- return user data with user operator out schema ([597adfe](https://github.com/bcgov/cas-registration/commit/597adfe5bc1d52b9ec7354cc27db1c98b5ba2077))
- use multistep accordion for user operator internal review ([e5cef93](https://github.com/bcgov/cas-registration/commit/e5cef93ba8055f267f28dba765a905ebe7d72dee))

### Reverts

- remove idir wf ([c000e05](https://github.com/bcgov/cas-registration/commit/c000e05489b9a7f63e5520ec0df748e03ca3ce3b))

## [0.1.1-beta-6](https://github.com/bcgov/cas-registration/compare/v0.1.1-beta-5...v0.1.1-beta-6) (2024-02-13)

### Bug Fixes

- access requests nextjs server component error ([e2ef027](https://github.com/bcgov/cas-registration/commit/e2ef027d5016037e2c7b42177b76476ddf98b627))
- add back new operator message ([bf7b970](https://github.com/bcgov/cas-registration/commit/bf7b9708f9695c54d5478820831173bc170b7e28))
- add k6 operation api query param ([c217fb0](https://github.com/bcgov/cas-registration/commit/c217fb0f7b5d244402c4f7756551638dbfc29976))
- add operations form section route for industry users ([e2e445e](https://github.com/bcgov/cas-registration/commit/e2e445ee1d463b8a3527a5251bd2ce1c3567a2cf))
- add optional chaining to datagrid map ([90735d6](https://github.com/bcgov/cas-registration/commit/90735d623990ff96370f74ab4d2a153bf5576c19))
- add page size to mui datagrid page size options ([2c6f680](https://github.com/bcgov/cas-registration/commit/2c6f680c1fede242e870a43f2837d143fc1d8ade))
- add partial user profile form data type ([a93c91b](https://github.com/bcgov/cas-registration/commit/a93c91b0297d54eb0ce5b5a0c04620df9b70a061))
- add unique constraint to user_operator table ([d54db0f](https://github.com/bcgov/cas-registration/commit/d54db0f1e1e47ff03968e32d3c2fb91f953093fe))
- attachments in undefined state ([cc9dc39](https://github.com/bcgov/cas-registration/commit/cc9dc390ae92b9ea115689035acb9d6406f22aba))
- datagrid sorting ([ba5f828](https://github.com/bcgov/cas-registration/commit/ba5f8281234dc5b0d1da35825595384c6af2a560))
- force accordion state rerender ([07291c7](https://github.com/bcgov/cas-registration/commit/07291c7d0297d15e57041d44986a1e583e16cbae))
- operation form operators business structures field ([c33c0df](https://github.com/bcgov/cas-registration/commit/c33c0df5e9ffeff9af8ad5c17a5d6877ecc8cc83))
- operation out schema rebase error ([1cddda0](https://github.com/bcgov/cas-registration/commit/1cddda03c96e3eb439e641f8ca87628ca32c43ca))
- operations k6 test due to rebase changes ([88e4bf0](https://github.com/bcgov/cas-registration/commit/88e4bf0157f834643a62f497d19c1b89731f4a19))
- operator out schema mailing address fields ([942ee21](https://github.com/bcgov/cas-registration/commit/942ee2115028a954c183a137e795ca3ecea0765c))
- optimize get operations endpoint ([3dcabfb](https://github.com/bcgov/cas-registration/commit/3dcabfb56d8666b6ca2a0c61bb0e89d70fed15b9))
- remove session loading from header ([ac9cd33](https://github.com/bcgov/cas-registration/commit/ac9cd33b1c5c458d44c5e716cfff9db9156470ee))
- user operation list out for pagination out ([c00b371](https://github.com/bcgov/cas-registration/commit/c00b3714defab5838b61aa975ba23092371152b3))
- user operator form industry user conditionals ([e9b22c9](https://github.com/bcgov/cas-registration/commit/e9b22c974d23660958b7c9409a082aa1e73f2fcf))
- user page datagrid regression ([22e24be](https://github.com/bcgov/cas-registration/commit/22e24be050efeb26876bfe20602eb80d4c0ac3ae))
- user profile null values not triggering form validation ([6e1831e](https://github.com/bcgov/cas-registration/commit/6e1831e358dc90be458c69f4017f19386715ee02))

### Features

- add accordion component ([c6a9afb](https://github.com/bcgov/cas-registration/commit/c6a9afb097ab5d93f65a3b8076d0fa309e6de50f))
- add multistep accordion expand/collapse all buttons ([28e8523](https://github.com/bcgov/cas-registration/commit/28e852374e239e924232a1315561edc848dce30e))
- add numbered pagination component to mui datagrid ([00596e2](https://github.com/bcgov/cas-registration/commit/00596e2230892d9c269a720102a4af92434e0136))
- add operation internal review form ([4d338bf](https://github.com/bcgov/cas-registration/commit/4d338bf6c6e422a7c6f390988ac6a424a48686a0))
- add operations internal user ui schema ([8ada345](https://github.com/bcgov/cas-registration/commit/8ada345c5f0ac0823d32c40f03136e40a63642a8))
- add operator datagrid serverside sorting ([5f65124](https://github.com/bcgov/cas-registration/commit/5f6512476434ed451223225794f53c4c31d4f8e8))
- add server pagination sort support for operation datagrid ([40e4616](https://github.com/bcgov/cas-registration/commit/40e4616ff99b7fa4ea04efc44753171759572939))
- add server pagination to operator datagrid ([90fcddd](https://github.com/bcgov/cas-registration/commit/90fcdddce130157cce5723f0070efb6e80204f45))
- conditionally show the operations tile ([f0da614](https://github.com/bcgov/cas-registration/commit/f0da614c0dc2de9d3ec7f1536717ae6130b1bef9))
- enable server side pagination for operations datagrid ([82816e9](https://github.com/bcgov/cas-registration/commit/82816e9e0c1a0785f057fbce5851049981c1ff8f))
- make internal user operation schema ([55a673a](https://github.com/bcgov/cas-registration/commit/55a673a1fac9c0ba55f2e3c24a18159f6f038b17))

## [0.1.1-beta-5](https://github.com/bcgov/cas-registration/compare/v0.1.1-beta-4...v0.1.1-beta-5) (2024-02-02)

### Bug Fixes

- add physical_street_address field to `OperatorOut` schema ([1234fb4](https://github.com/bcgov/cas-registration/commit/1234fb4b6ddee5f4474b02e81d6e1f3d33f6d99e))
- comment multiple operators schema serverside code ([19adef6](https://github.com/bcgov/cas-registration/commit/19adef6e9e9c8b4addfeab32f2626162e0b7c71d))
- correct operation id ([d466ad8](https://github.com/bcgov/cas-registration/commit/d466ad844347bd3e823e85568670ff2b448e4e72))
- document api error ([bf57458](https://github.com/bcgov/cas-registration/commit/bf574580967a9da48748a99bcf82f12bce76a759))
- don't save address when creating operations contact ([5f1bef7](https://github.com/bcgov/cas-registration/commit/5f1bef762d68b4227e6c7f55061a89f7f2e507cf))
- ensure configMap is in place prior to TF job ([64ba3f6](https://github.com/bcgov/cas-registration/commit/64ba3f6c02e8a59bfba22605b466b6ac74e69712))
- error occurred in Server Component render ([ead3d47](https://github.com/bcgov/cas-registration/commit/ead3d47368a4ba7724661ed1e86733a19243d923))
- operation form point of contact required fields ([8bcf310](https://github.com/bcgov/cas-registration/commit/8bcf3109eee86f955a604d768e9a1b8804f8df4c))
- operators can only edit their own operations ([72cdae0](https://github.com/bcgov/cas-registration/commit/72cdae037e71f97038a51d06f03836aefb6b2aa6))
- re-enable pagination on mui datagrid ([d91a9d8](https://github.com/bcgov/cas-registration/commit/d91a9d8510fee76d8abc73f3fa18c3f6755e5cdb))
- rebase error ([d0a6dc2](https://github.com/bcgov/cas-registration/commit/d0a6dc2d3592de03a99d5f949fb15de0510a85e3))
- rename point of contact field ([df8a55c](https://github.com/bcgov/cas-registration/commit/df8a55c4dab06dcfb3df45d7d0d54e18879f2915))
- save bceid business name/guid to database ([dd958c6](https://github.com/bcgov/cas-registration/commit/dd958c632ad7adf346587f8abfe56769e6ad5c39))

### Features

- add ghg emissions section title ([c730b1d](https://github.com/bcgov/cas-registration/commit/c730b1d0240731aa6bc0473485df509e2fc485da))
- add opt in note ([e7772f5](https://github.com/bcgov/cas-registration/commit/e7772f55a76efd858953bbd4c33a0b72af0d0c17))
- add opt in section title ([94eb7b8](https://github.com/bcgov/cas-registration/commit/94eb7b8de36e4a01bcd46a7ee7d9e60b579aba6c))
- add point of contact section title ([fb7c43a](https://github.com/bcgov/cas-registration/commit/fb7c43a1cf49e6eb3f52380a2e32691de7d9acf7))
- bcghg id readonly ([6c001d6](https://github.com/bcgov/cas-registration/commit/6c001d6b84dd176c0e97a454f03fa3093993f9dc))
- make address field optional ([dc64ad7](https://github.com/bcgov/cas-registration/commit/dc64ad71f80c88a9afa19fab74129849594f9b27))
- operations api add save_contact query param ([db2e82b](https://github.com/bcgov/cas-registration/commit/db2e82b381e1f98c2001fcac5075d21a9bd458fc))
- update landing page design ([aafdcb2](https://github.com/bcgov/cas-registration/commit/aafdcb2eccd45fd0eb9b921961f2cb39fcf1c21c))

## [v0.1.1-beta-4](https://github.com/bcgov/cas-registration/compare/0.1.1-beta-3...v0.1.1-beta-4) (2024-01-26)

### Bug Fixes

- add noopener to bceid signup link ([9954743](https://github.com/bcgov/cas-registration/commit/99547435bf99728f2f309490ac1d95393c2e1a36))
- add status pill support for not registered status ([0e0d4f8](https://github.com/bcgov/cas-registration/commit/0e0d4f8928007cfc68664214d9c0bb570d91d7a3))
- allow custom redirect ([7c8f17f](https://github.com/bcgov/cas-registration/commit/7c8f17f600ee69f8112351aa6fe4ebdfc6209548))
- archive contacts error ([c27c3fb](https://github.com/bcgov/cas-registration/commit/c27c3fb1f0d003ee1c4d7c04786b0bba93f12c35))
- boro id fixture causing operations model tests to fail ([1c5b36d](https://github.com/bcgov/cas-registration/commit/1c5b36d955918a4972e8298057a70d2336b76640))
- cas_analyst operator dashboard url ([f71c892](https://github.com/bcgov/cas-registration/commit/f71c892d26ef84dcc34fd4b8750d1f810802b999))
- cas_analyst user operator form section route ([32c4936](https://github.com/bcgov/cas-registration/commit/32c493664d01085f62b421ef410807d29db00c60))
- conditionally render new operator message ([48b2f21](https://github.com/bcgov/cas-registration/commit/48b2f219e2d4747a29c25ed27abf695c72f20341))
- create senior operator id error ([18ea374](https://github.com/bcgov/cas-registration/commit/18ea37421c859a38b4c34ada6768518f2e29bab6))
- disable user operator editing for cas internal users ([214c112](https://github.com/bcgov/cas-registration/commit/214c112633cc9defd5cd32b75b4ae306fece2799))
- edit error when user role is reporter ([014f635](https://github.com/bcgov/cas-registration/commit/014f635ae7cfc568770785564e8e59df56dfb608))
- header title responsiveness ([f7e3373](https://github.com/bcgov/cas-registration/commit/f7e33732027b33a48559b4a29e3b60d7db7fd774))
- hide duplicate heading in field template ([bd2b5b8](https://github.com/bcgov/cas-registration/commit/bd2b5b8508226117b1ddfe9300b2c18f7c83d107))
- home page grid container takes up remaining width ([500d73f](https://github.com/bcgov/cas-registration/commit/500d73f583031c083f75dc0f18965b4d4751cd14))
- homepage grid responsive order ([344d229](https://github.com/bcgov/cas-registration/commit/344d2292d4e41acb3645c41dc56ab128360f5417))
- incorrect logic to show missing operator information message ([b55bb20](https://github.com/bcgov/cas-registration/commit/b55bb204d1d52fae8687feeafc3ece87f6b1b101))
- landing page grid full screen ([3223989](https://github.com/bcgov/cas-registration/commit/32239897dbd24ae99987c1a19ac2b4209146fddc))
- missing business_structure field error ([61d1d5e](https://github.com/bcgov/cas-registration/commit/61d1d5ed61efef718919b0c9c5394de7624b97f2))
- move datagrid flex column ([ff37e9f](https://github.com/bcgov/cas-registration/commit/ff37e9fa5524703935a52971e049b31bfc1777de))
- multistep header divider regression ([d0aef5f](https://github.com/bcgov/cas-registration/commit/d0aef5f8465f18b1f7de2a48fdebaec3e4fe8cb2))
- operations form missing header ([a728f93](https://github.com/bcgov/cas-registration/commit/a728f93212aef129a14f96f46e9505b1aa238aab))
- operator redirect route ([ab5f61a](https://github.com/bcgov/cas-registration/commit/ab5f61af9d33c926d3563e9d31ee913b91cd8203))
- pending message regression ([2cad452](https://github.com/bcgov/cas-registration/commit/2cad4521732b89803352eaf88db1a451ecc72470))
- pre commit error ([2b15341](https://github.com/bcgov/cas-registration/commit/2b1534133093e259a7e1f6c5b73b439450745649))
- rebase error ([3770fe5](https://github.com/bcgov/cas-registration/commit/3770fe5c532db8450f086a723e73afd285940796))
- rebase error ([c724624](https://github.com/bcgov/cas-registration/commit/c7246241fe666ad8f1a2fda5cea6dea10c1ff0c7))
- rebase errors ([eae3513](https://github.com/bcgov/cas-registration/commit/eae35130a1fde007ac3cfed9b3bb11867e2204d1))
- redirect to form for pending status on select operator page ([dfd6136](https://github.com/bcgov/cas-registration/commit/dfd613609ecd4598414196657b000069344a8a8f))
- remove placeholder text ([bb2b9a7](https://github.com/bcgov/cas-registration/commit/bb2b9a7c3245773867197b7ae57cdfa774219788))
- revalidation error ([ff9b262](https://github.com/bcgov/cas-registration/commit/ff9b262f6cb651abd0a20bb48402f8c7e5d3e29b))
- revert user operator form api logic ([2e36c0b](https://github.com/bcgov/cas-registration/commit/2e36c0bbd0698c55683b98c0267312303ad36668))
- save user_operator after setting role ([eb9e6a3](https://github.com/bcgov/cas-registration/commit/eb9e6a3bb99ff9ac13f63154dcc0594d1ef3387c))
- select operator api url ([2629ee1](https://github.com/bcgov/cas-registration/commit/2629ee1aeb8bf1dd8679286d117ee2762b0678d3))
- set flex: 1 to datagrid columns to expand if user zooms out ([f1a7639](https://github.com/bcgov/cas-registration/commit/f1a7639d2c5c7c7a0acfe83cc8c7af5cd7e04eb7))
- status enum import ([b272122](https://github.com/bcgov/cas-registration/commit/b2721227d66ae419c91a43b8ce3a971a1a997d62))
- test dummy data sonarcloud issue ([33ed9f8](https://github.com/bcgov/cas-registration/commit/33ed9f8734749d987967ad2cd14461cd3a8edaa4))
- undo contact form operator id change ([cfbb634](https://github.com/bcgov/cas-registration/commit/cfbb6342b7bf0922f27e85f9b44fa78dddb2bcb5))
- update imports after rebase ([a109347](https://github.com/bcgov/cas-registration/commit/a1093470f38cd5d4bf7380c550b7f69bda317242))
- update user operator on save ([b3c6cd0](https://github.com/bcgov/cas-registration/commit/b3c6cd01b617ad67e5fafda4ee567b3d08a93ffa))
- update user operator tests after rebase ([6d89e01](https://github.com/bcgov/cas-registration/commit/6d89e01f3bf2bcac6136cb750df01603c385d721))
- use operator revalidation ([de74182](https://github.com/bcgov/cas-registration/commit/de7418245a591179a08698acbbf9694e709a5aac))
- user can only fetch own user operators ([bea8995](https://github.com/bcgov/cas-registration/commit/bea8995be2bdf94b3499f0cb9105722b11b63f12))
- user operator api regression ([58f09bc](https://github.com/bcgov/cas-registration/commit/58f09bc3c6489d149ab72737b108bdacb83e0745))
- user operator contact returns user operator id ([355cf19](https://github.com/bcgov/cas-registration/commit/355cf198485cc3eaa74cf074d9b73d21fdeb7a79))
- user operator form missing header ([e0e986b](https://github.com/bcgov/cas-registration/commit/e0e986bb14b113bbae6a80cffa40c216ca51f0e3))
- user operator form url ([8397b26](https://github.com/bcgov/cas-registration/commit/8397b26ace64f559e1d507cd5455d3c305399293))
- user operator get api error for cas users ([6ff9957](https://github.com/bcgov/cas-registration/commit/6ff9957268476b3e8f2109d32c361180cd281825))
- user operator get api rebase regression ([d125a5f](https://github.com/bcgov/cas-registration/commit/d125a5ff4088274e42b810e6df9f64310a444e3e))
- user operator multistep route for cas internal ([6f126ca](https://github.com/bcgov/cas-registration/commit/6f126ca52adbc3fabef07ccd21cfc31455e1c406))
- user operator redirect url ([ea65b56](https://github.com/bcgov/cas-registration/commit/ea65b56146be6a89585277b3f38e68c476030f5e))
- user operator tests ([5811eac](https://github.com/bcgov/cas-registration/commit/5811eac5b59edf20fa27a6db9add338da16a145b))
- user operator typescript error ([36e372b](https://github.com/bcgov/cas-registration/commit/36e372b76ae4478d5fe80e2e5169f1b6f90836e6))
- user operator typescript error ([17d7ef8](https://github.com/bcgov/cas-registration/commit/17d7ef8c9deb0343f3723cb4691e90b63cfbea94))

### Features

- add bceid business env var and use on landing page ([8694898](https://github.com/bcgov/cas-registration/commit/8694898f4bcaf6391222d7c41730a879b5dcde9a))
- add boro id column to operation table ([0b43b9e](https://github.com/bcgov/cas-registration/commit/0b43b9e1e890b8b89aa20f32f6d4d271625f6728))
- add custom header titles option to multistep form base ([d019151](https://github.com/bcgov/cas-registration/commit/d019151b48157bca4a9ed50d140934d5c7dd2359))
- add custom title to statutory declaration field ([c99c813](https://github.com/bcgov/cas-registration/commit/c99c81356a89d9fa9f065db46f07e43b1481ec5e))
- add get /user-operator-id api route ([36af1f9](https://github.com/bcgov/cas-registration/commit/36af1f93cd72027a6310be9c5e35fe97c2e734c7))
- add get env value action allow list ([0cec719](https://github.com/bcgov/cas-registration/commit/0cec7192a547a7659381b6d5f91311ebec6e1427))
- add multistep form edit button ([4caa438](https://github.com/bcgov/cas-registration/commit/4caa438f5464c80303c4d959c1f94a7dd3a05b16))
- add nextjs default envs for dev test and prod ([c906e04](https://github.com/bcgov/cas-registration/commit/c906e0428c1d8ba10fa30d976d05974b0cf5d4af))
- add operator column to operation table ([e2b887b](https://github.com/bcgov/cas-registration/commit/e2b887b24b810a64a2ae991b2027aca84a62a700))
- add placeholders for empty operations table fields ([62771ff](https://github.com/bcgov/cas-registration/commit/62771ffcb1a979ea4978fea07a68606f5e4700e7))
- add status pills to operation dashboard ([e5cce12](https://github.com/bcgov/cas-registration/commit/e5cce12152f18ca550bef9cfc7b8f7d6a942e21c))
- add statutory declarations disclaimer message ([353cc42](https://github.com/bcgov/cas-registration/commit/353cc425c9e09d42f6e35f363eed5301df218a26))
- add submission_date column to operations model ([2bb2fab](https://github.com/bcgov/cas-registration/commit/2bb2fabc616daa648d1d701ad67c956f06813c39))
- add support for multiline status in status pill ([805b3be](https://github.com/bcgov/cas-registration/commit/805b3befb9134c12574e716ef2973a56a75ac203))
- add user operator put api update routes ([3e2d88d](https://github.com/bcgov/cas-registration/commit/3e2d88dd34c1ab61ea3ba336920e599afe7da5f0))
- approve operator when granting boro id ([48fd96d](https://github.com/bcgov/cas-registration/commit/48fd96dec032c90a4e3cf40bd3c240a726c0960b))
- break instead of truncate long strings in datagrid ([7d7ff33](https://github.com/bcgov/cas-registration/commit/7d7ff33266835687f86822d77e8fb57f72b69bba))
- disable user operator multistep form if status is pending ([5499b66](https://github.com/bcgov/cas-registration/commit/5499b66798990768d2f1fa339c54c13eb40b7225))
- dynamicaly show operations table operator column based on role ([4b1bb77](https://github.com/bcgov/cas-registration/commit/4b1bb773e31e7dafd7a79608a5b9bef11b78dc0f))
- format submission_date in operations table ([d8451f9](https://github.com/bcgov/cas-registration/commit/d8451f9c36ebe9fd312ab28bb2d073c442e7f932))
- line break multistep header titles when more than 2 pages ([7ae9f6f](https://github.com/bcgov/cas-registration/commit/7ae9f6f78ac94d90c6adb1bda7105663565e5896))
- redirect to operator form depending on status ([78e4d05](https://github.com/bcgov/cas-registration/commit/78e4d056a0ec319f8cea19ed0972c7f8a3a3dea9))
- redo home page content ([c1054c5](https://github.com/bcgov/cas-registration/commit/c1054c5144869e7df33c2f95900c8afb0976d000))
- refactor and delete contacts of an operator if request rejected ([f080246](https://github.com/bcgov/cas-registration/commit/f0802469466dc7ebbcd78a70af5aff63e80441f8))
- remove operations table registration id column ([9796996](https://github.com/bcgov/cas-registration/commit/9796996ac6be3fead2e57c9d2c7cc6c96fca11f0))
- return operator name in operation out schema ([8a7f55d](https://github.com/bcgov/cas-registration/commit/8a7f55d1c52bb115b0159a7d850bb9643fda017b))
- statutory declarations is required ([5a29132](https://github.com/bcgov/cas-registration/commit/5a2913201f94a8fb40edb00ed07f47bd74984a83))
- style operations dashboard action button ([c979147](https://github.com/bcgov/cas-registration/commit/c979147517304b2a310042c2db69929467f2822a))
- throw error if custom title length does not match schema ([3e1821f](https://github.com/bcgov/cas-registration/commit/3e1821f267a3d5c160bdcfba5a8833bfc16902b5))
- update events json content ([9ab52bd](https://github.com/bcgov/cas-registration/commit/9ab52bd1d9bf475591085429a03d0c1ebce00e1f))
- update submission_date column on operation submit ([cbb2be5](https://github.com/bcgov/cas-registration/commit/cbb2be51ce353223fa96ed08ef2d8c60b04835cc))
- view multistep operator form depending on status ([bd92f41](https://github.com/bcgov/cas-registration/commit/bd92f41fb7dcef8197ccf4148b8f8112e14ce8c9))

## [0.1.1-beta-3](https://github.com/bcgov/cas-registration/compare/0.1.1-beta-2...0.1.1-beta-3) (2024-01-18)

### Bug Fixes

- adjust operator dashboard column widths ([963528b](https://github.com/bcgov/cas-registration/commit/963528b197ed978bccb35b89fed9efff7d90da8a))
- correct User Access Management tile permissions ([28af616](https://github.com/bcgov/cas-registration/commit/28af616dc35d854135a526008821223b91f16b1a))
- disable change request for prime admin request ([cc21801](https://github.com/bcgov/cas-registration/commit/cc218015603bd4a2e91726931da7ef876121e0d6))
- disable multistep form base submit button while submitting ([e0a7858](https://github.com/bcgov/cas-registration/commit/e0a78582414d1b617864bbecf86d28ee876a5328))
- disable user operator conact form submit button while submitting ([794af30](https://github.com/bcgov/cas-registration/commit/794af30278798e5c2c8a0ebbb3089d9b76c33a54))
- display & save correct user names ([ac9a411](https://github.com/bcgov/cas-registration/commit/ac9a41172b905c8ad138e9ebeb05648361db1b2e))
- duplicate variable names ([93cfd0c](https://github.com/bcgov/cas-registration/commit/93cfd0cac9234d4b77c80f0f05f71d93edf50307))
- handle form state externally to prevent data loss on error ([52e2c30](https://github.com/bcgov/cas-registration/commit/52e2c30aeb8485d5d1178580bf170f96b84cedfc))
- is_application_lead_external 'no' error ([b254ee8](https://github.com/bcgov/cas-registration/commit/b254ee8cb206ca9313d1926e46331f698c1958f8))
- logout- redirect self to keycloak logout ([70fd4b2](https://github.com/bcgov/cas-registration/commit/70fd4b282ff96dae288fb7a008f1d1419d480827))
- logout- redirect self to keycloak logout ([f969697](https://github.com/bcgov/cas-registration/commit/f9696973c8fea4bf85ebf8f5229313b953e8cbb5))
- logout- redirect self to keycloak logout ([40fa8ca](https://github.com/bcgov/cas-registration/commit/40fa8ca5b595507537ca752a31c7b7030d501138))
- operations status column width ([df2ccfc](https://github.com/bcgov/cas-registration/commit/df2ccfcda48b353d9282128754adc88c3f1fa693))
- operations table column width update ([9d4d2ba](https://github.com/bcgov/cas-registration/commit/9d4d2ba8ba399cd419818dacda739d5e1608b62a))
- prevent redirect on signout ([749f49f](https://github.com/bcgov/cas-registration/commit/749f49f509afb4ec66a92df0ff84624970994a3e))
- prevent redirect on signout ([2f14cf5](https://github.com/bcgov/cas-registration/commit/2f14cf571dacea493f16ec7fe50570e292aa7eec))
- save application lead data in database ([20fe802](https://github.com/bcgov/cas-registration/commit/20fe80218cd2e1e134ffa9543d801b1f4a0e8096))
- set external form state on submit ([57bf285](https://github.com/bcgov/cas-registration/commit/57bf285f4f58860927ca3a1e82e4d3876cbbf447))
- show cell border in mui datagrid ([cc35d83](https://github.com/bcgov/cas-registration/commit/cc35d836ab5898344945227c79a88beef821c967))
- transform application lead data for operations form ([4eca5b8](https://github.com/bcgov/cas-registration/commit/4eca5b8d69d16ba971fff8caf016446f7a624e0b))

### Features

- add change request status ([569dfca](https://github.com/bcgov/cas-registration/commit/569dfcab699c5c5176b076902238d31e4dd20ec4))
- add request change component ([21bc68e](https://github.com/bcgov/cas-registration/commit/21bc68e9af9c06eb6c755943a31d97db04eccd5c))
- add reset error prop to form base ([97dc590](https://github.com/bcgov/cas-registration/commit/97dc590c83bcd8feac114edfaf9160aceba666f5))
- add undo request change ([46e3a25](https://github.com/bcgov/cas-registration/commit/46e3a2527d3f49922ce4dabf22701cc629af25bd))
- change action style for operator dashboard ([79363ca](https://github.com/bcgov/cas-registration/commit/79363cad6a0cafd3472ff0672a637d6c43878c22))
- redo operations application lead form ([b7f8032](https://github.com/bcgov/cas-registration/commit/b7f8032f0c77424f26b4393ac2de1e032644ee06))
- style mui datagrid header ([0befd84](https://github.com/bcgov/cas-registration/commit/0befd84ac3787551fc4d12a51b5d318d3b13530b))
- style mui datagrid header icon ([224c90d](https://github.com/bcgov/cas-registration/commit/224c90dad0d87293cf53a8f070b23f4de0eefa85))
- update status enums ([5fe5c04](https://github.com/bcgov/cas-registration/commit/5fe5c040d21f04588b6912d780f208098a81b3c3))

## [0.1.1-beta-2](https://github.com/bcgov/cas-registration/compare/0.1.0-beta-1...0.1.1-beta-2) (2024-01-10)

### Bug Fixes

- add missing operations pages in idir routes ([3a5b7eb](https://github.com/bcgov/cas-registration/commit/3a5b7eb2e2a9def9b42b43b659c41f5013f6585a))
- add user_operator_status to type ([d890adc](https://github.com/bcgov/cas-registration/commit/d890adcb1477db273ac775edd4851d85451a3fcd))
- all user roles can navigate the multistep forms ([55f9c84](https://github.com/bcgov/cas-registration/commit/55f9c840523e16384afc4ad12156d2a90d02e06a))
- checkbox widget styling ([97eb150](https://github.com/bcgov/cas-registration/commit/97eb1507009ed5e5888d6cbbca96635b52f940ed))
- disable user operator form for cas admin ([ffa531e](https://github.com/bcgov/cas-registration/commit/ffa531e94205126f3543fc3f4276945c9ceeb82a))
- idir names entered into the db incorrectly ([1a09cf8](https://github.com/bcgov/cas-registration/commit/1a09cf8d533c706ec60e9c82ef9baba3ac290b90))
- make revalidate path argument optional ([4696831](https://github.com/bcgov/cas-registration/commit/4696831ae0f6ffaf740f2a384152d56ff1b11649))
- multistep form disabled next button ([601cb6a](https://github.com/bcgov/cas-registration/commit/601cb6a54116f45a2646566813217cc36454412e))
- multistep form url ([4b0a942](https://github.com/bcgov/cas-registration/commit/4b0a942ad45ceef45523ea90ecfa5909e83fe9bc))
- multistep form url ([cf30576](https://github.com/bcgov/cas-registration/commit/cf30576220229b4af86b692f002bc57600f861fd))
- no user operator id error ([362feb6](https://github.com/bcgov/cas-registration/commit/362feb6aed82b859f342833f9b9a6ee23ed57eef))
- no user operator id error ([6cd7fc5](https://github.com/bcgov/cas-registration/commit/6cd7fc56bc990f64488b930b5e7e8f2912c0990b))
- null user operator id ([cdd0dc9](https://github.com/bcgov/cas-registration/commit/cdd0dc9e605a62026f7c86cc1aad506cf523efd1))
- operator search dropdown open logic ([4f3f420](https://github.com/bcgov/cas-registration/commit/4f3f420652d242368f862711c68192722baf948f))
- oversized submit buttons ([555a5be](https://github.com/bcgov/cas-registration/commit/555a5be8e273c21a75d4b8605a7b7f592008a896))
- refactor `UserOperatorMultiStepForm` component and fix the issue ([05d0fa3](https://github.com/bcgov/cas-registration/commit/05d0fa350866cbfa2abfb50a0038d2687c67e43a))
- remove code that prevented user to the 3rd flow of admin request ([293af70](https://github.com/bcgov/cas-registration/commit/293af7074dc4d0fd9cae7659b239a35d4e1d44a8))
- remove margin from submit button ([6c96515](https://github.com/bcgov/cas-registration/commit/6c96515fbfac708fd9d57c0296da19d998f46ad3))
- remove partial types ([1af14c6](https://github.com/bcgov/cas-registration/commit/1af14c6af1c6f849aded2b8ddb82a3486c5f1050))
- restrict operations review to cas internal ([4491bcc](https://github.com/bcgov/cas-registration/commit/4491bcc46a46998a77ec9dedda591153330e3415))
- search dropdown on error ([6e504dc](https://github.com/bcgov/cas-registration/commit/6e504dc840b757d830eb52326c63cb4f8469be66))
- stop end point call if no data in operator search ([30b3ac6](https://github.com/bcgov/cas-registration/commit/30b3ac6fcfd5ceae9c6e416443f9842303a5a9ad))
- use glob pattern to reach nested fixtures ([9da892f](https://github.com/bcgov/cas-registration/commit/9da892feba4634b2deb8fbc46d17b8063a3c7619))
- use phone widget in user profile form ([1e4090b](https://github.com/bcgov/cas-registration/commit/1e4090bf8a518bff3c574b5a61cb5efc7f04ddc2))
- user fixtures broken phone numbers ([59956f4](https://github.com/bcgov/cas-registration/commit/59956f427e815345ac5fbefb646411d47d987197))
- user operator form data ([fc67d7e](https://github.com/bcgov/cas-registration/commit/fc67d7e97424820270aa1aed48d25e72f3d75a14))
- user operator form data ([cf6cb70](https://github.com/bcgov/cas-registration/commit/cf6cb70a789bb4aef3957365d612486a87c4f54f))
- user operator form data ([8f0ddbd](https://github.com/bcgov/cas-registration/commit/8f0ddbdc0e4d8ff44e94f455015c0a999564466b))
- user operator form regression ([f871e7c](https://github.com/bcgov/cas-registration/commit/f871e7cba37f3ca37e5572b76126f98615f26850))
- user operator multistep form display logic ([0a53b0f](https://github.com/bcgov/cas-registration/commit/0a53b0f2bb548da720098191cfcb29647ec31193))
- user operator review success/error display ([b0fc26e](https://github.com/bcgov/cas-registration/commit/b0fc26e9a1fa9f4f95aa144657345eaa438a9872))
- user operator status model ([7b5aadd](https://github.com/bcgov/cas-registration/commit/7b5aadde649be07054748e7dd624a3c3d89e5530))
- UserOperatorReview.tsx ([0430ff7](https://github.com/bcgov/cas-registration/commit/0430ff79fb05ffe2e86da3e67f2b539b32661d98))
- useSession missing props ([5abce6b](https://github.com/bcgov/cas-registration/commit/5abce6b7b8150f9fe67b2c691b5c83539eb1cac4))

### Features

- add audit columns - first draft ([7e0b8fe](https://github.com/bcgov/cas-registration/commit/7e0b8fe937940c82e0f2f97313459769a7c96b8e))
- add audit columns - first draft ([a4faa15](https://github.com/bcgov/cas-registration/commit/a4faa158abf57cf03ea8b935c563306c46af977a))
- add auth protection to all endpoints ([290a5f9](https://github.com/bcgov/cas-registration/commit/290a5f981b1c7578c5d1a751faeaa71c665fa2d5))
- add checkbox widget ([9194f27](https://github.com/bcgov/cas-registration/commit/9194f27cde30adfa8932a12eeee5a73f0b747f91))
- add operator legal_name api search route ([3d35c71](https://github.com/bcgov/cas-registration/commit/3d35c71ed4ac8b13b3b26bb33d4c75b3e9520cee))
- add operator search widget ([315ba3a](https://github.com/bcgov/cas-registration/commit/315ba3ad7cfc9577bd58c2a21b88268ead0fec04))
- add`BcObpsRegulatedOperation` model ([8e687bf](https://github.com/bcgov/cas-registration/commit/8e687bf6ddf1324c79e62d10d83a478f58b8b592))
- cas users can approve/deny operator and users separately ([b73daf3](https://github.com/bcgov/cas-registration/commit/b73daf3618192ed3256ff41d629d7e32c31d6931))
- disable submit if cas admin ([ce5cf7d](https://github.com/bcgov/cas-registration/commit/ce5cf7d98cfc305844b0b03cb0cd8487fe7cdcd7))
- set clear on blur to false in operator search widget ([26d763e](https://github.com/bcgov/cas-registration/commit/26d763e4e2ce470185262b1f6f5a2fe6ac51a682))
- update field template with submit buttons error handling ([cf2a21c](https://github.com/bcgov/cas-registration/commit/cf2a21cd5affb0784a1ae10d75cf19d9d5b1d7cb))
- update mui no options text and dropdown handling ([3145226](https://github.com/bcgov/cas-registration/commit/3145226fcf25a7df1629b3dbedcaf9a3ece6e3ce))
- update select operator form schema ([badf3c0](https://github.com/bcgov/cas-registration/commit/badf3c03b5cae79374787e35b1483221b926da14))

# [0.1.0-beta-1](https://github.com/bcgov/cas-registration/compare/0.1.0-alpha-1...0.1.0-beta-1) (2023-12-15)

### Bug Fixes

- add credentials secret to one-liner and name variable consistently ([bee9a23](https://github.com/bcgov/cas-registration/commit/bee9a2349a47b22ff7e6e19aecfe03b54d4a3a96))
- add default country to phone widget ([717e19f](https://github.com/bcgov/cas-registration/commit/717e19f90dfde3e089aa757838c56d24611784d1))
- add disabled props to custom widgets ([ea5e951](https://github.com/bcgov/cas-registration/commit/ea5e9511a6c0b516d8cef5572d5820a28e640d96))
- add file widget disabled colour ([2a5f7be](https://github.com/bcgov/cas-registration/commit/2a5f7be4d4b109840322053cb895ea7b2dc7bcb2))
- add header icon link and minor style improvements ([13824ea](https://github.com/bcgov/cas-registration/commit/13824eaac42ae61a730a6a385daae98b424d4944))
- add min width to multstep header circles ([a63d00d](https://github.com/bcgov/cas-registration/commit/a63d00d1a1f4846fc6ef699ac1f4e8fb04c9ac93))
- add multistep support to operations edit ([51b1df5](https://github.com/bcgov/cas-registration/commit/51b1df5f82354436fb638bc82a9dd92cc043600c))
- add name to file and text widget input ([190d380](https://github.com/bcgov/cas-registration/commit/190d380e5cbccf7a99f6aa6a2110ae1ab4fb9548))
- add phone format to so_phone_number field ([d496266](https://github.com/bcgov/cas-registration/commit/d496266db3b17a36326725788d1a6ba4a3e980f8))
- add readonly/disabled state to custom widgets ([c1fec7a](https://github.com/bcgov/cas-registration/commit/c1fec7afe29a6db70a1d3e15401b2010e6b9f2eb))
- adjust main div padding ([247c0d0](https://github.com/bcgov/cas-registration/commit/247c0d05924fdc2b87dc20960e09d4cb647e812f))
- adjust main div padding ([1655919](https://github.com/bcgov/cas-registration/commit/16559197f089b03aff1269b46928109bd787c7dd))
- alert icon shrink ([9336043](https://github.com/bcgov/cas-registration/commit/9336043e775c35bd5cee756639e355c19f7f309c))
- application lead ui widget ([e6a53fe](https://github.com/bcgov/cas-registration/commit/e6a53fec8dd8b521ddc1fed553954109d6230fee))
- array field template ([d0ed2dd](https://github.com/bcgov/cas-registration/commit/d0ed2dd54fbaa7f9ffbb6435f69d86c77178028d))
- assign verrified_by by ID rather than object ([a93271b](https://github.com/bcgov/cas-registration/commit/a93271be0b32522285721bcdaf5abd23e393af5b))
- backend tests failing due to fixture error ([89e997c](https://github.com/bcgov/cas-registration/commit/89e997c409faa3bf7fc11ff24fb3c8fae3a24a77))
- bceid idp hint ([cf41618](https://github.com/bcgov/cas-registration/commit/cf41618548d335cabecdbf9202a20ee913805b89))
- breadcrumbs hidden due to navidation updates ([7c50c5d](https://github.com/bcgov/cas-registration/commit/7c50c5d0cefd4d889ef8c033696aa5a4a0ae1a9f))
- breadcrumbs hidden due to navidation updates ([df13a99](https://github.com/bcgov/cas-registration/commit/df13a9928bd3fa722e56c8af32135a46358cee36))
- breadcrumbs responsive height ([ad61ced](https://github.com/bcgov/cas-registration/commit/ad61ced8d78f82efa9f3099595c8a6003ee8bd83))
- business_structure field is foreign key ([25fd259](https://github.com/bcgov/cas-registration/commit/25fd2599f24406a7dd91d6e3b99938e350b661f5))
- change backend config property to match job manifest ([2e48692](https://github.com/bcgov/cas-registration/commit/2e48692f44620da3b589d3158adcc4edfb0e3d25))
- change name to what Postgres expects ([ae66cc5](https://github.com/bcgov/cas-registration/commit/ae66cc56094f17467897eb1207fdf29d8f1f9228))
- change string to enum in test ([fe1789e](https://github.com/bcgov/cas-registration/commit/fe1789ee27d6b37b5f26cd937391bc5cbe875128))
- code review updates ([e3526fe](https://github.com/bcgov/cas-registration/commit/e3526fe4d9290e23be56af34a3dde99047babfc6))
- combobox and multiselect disabled state ([be78aff](https://github.com/bcgov/cas-registration/commit/be78affca23707314231ebc9007c3b6143569473))
- combobox enum error ([6965bb5](https://github.com/bcgov/cas-registration/commit/6965bb5b0338ca30ccb02303a872768d8dfa70d9))
- correct output to remove duplicate protocol prefix ([6ece32a](https://github.com/bcgov/cas-registration/commit/6ece32a8654e9bc30f686b98a8567f343fda4ecb))
- correct route for operations table for bceid users ([a085fd6](https://github.com/bcgov/cas-registration/commit/a085fd6de700ab349f4ef929e022b5aaed070c06))
- database binding member not correctly addressed ([5c5c73f](https://github.com/bcgov/cas-registration/commit/5c5c73fd0b1110b13bfc31193fd45af3d0600863))
- directory should be written as directory 😵 ([f5d8aae](https://github.com/bcgov/cas-registration/commit/f5d8aae60c3552bf74eb4e874173dd6f9c2d0c33))
- duplicate keys in operations ui schema ([1954749](https://github.com/bcgov/cas-registration/commit/1954749524746459b07f8e6d3fabc07091f3be40))
- enums architecture ([bcba247](https://github.com/bcgov/cas-registration/commit/bcba2474054aaa01fac0be663c7268b94fce7fea))
- field template required regression ([57b1d29](https://github.com/bcgov/cas-registration/commit/57b1d296269d0e7c158276b39f31ff2c69b297b0))
- filter by operation id ([41ab6c8](https://github.com/bcgov/cas-registration/commit/41ab6c8c4045a0970c48e5e87d0c5cb6653b1135))
- fixup add email and user_id to fetch and interface ([3c4b954](https://github.com/bcgov/cas-registration/commit/3c4b954d928cc5f5892b32405fc46f748a129599))
- fixup the fix ([17709f0](https://github.com/bcgov/cas-registration/commit/17709f00fc029698d984f790cb03112e07e07c35))
- footer alignment ([449c91b](https://github.com/bcgov/cas-registration/commit/449c91ba6747cb5099dacbc2d4ea612360ca56b6))
- formdata missing id field ([a98c10b](https://github.com/bcgov/cas-registration/commit/a98c10b7eebde841231c6c2e22dafe1329bf2683))
- give pod more memory for terraform execution ([e4ea74d](https://github.com/bcgov/cas-registration/commit/e4ea74d7dd04ace4abb7ad8ac99114200d12dc0d))
- handle api errors in `actionHandler` function ([b4b882d](https://github.com/bcgov/cas-registration/commit/b4b882df49d45685f237c5cb427c640908535632))
- header colour ([ecde25b](https://github.com/bcgov/cas-registration/commit/ecde25bf4e22291a20bd96c5cd1ec684708a74f0))
- header colour regression from mui theme update ([8395816](https://github.com/bcgov/cas-registration/commit/83958160ac93574025b643ec8adb5b125a6d85e6))
- header merge spacing ([1d91d6e](https://github.com/bcgov/cas-registration/commit/1d91d6e01fc8048cd03904924bb79742ef582203))
- is label rebase issue ([a3ca151](https://github.com/bcgov/cas-registration/commit/a3ca151ba9cbb782052590803f0acc4e2db64868))
- make multiple_operator business_structure field a foreign key ([b44dd15](https://github.com/bcgov/cas-registration/commit/b44dd15f28644cc4c03da74cec19c5b054a17ce5))
- make ui:hidden work correctly with inline field template ([38de8f5](https://github.com/bcgov/cas-registration/commit/38de8f574f39be9c073e9b98a2fe19f67d68ca82))
- misleading operation db comment ([c33a8f0](https://github.com/bcgov/cas-registration/commit/c33a8f0954360b098e9db0a5b196ae1e0e4a0789))
- move mulistep buttons to formbase children ([4474432](https://github.com/bcgov/cas-registration/commit/447443201259d230544c80b0b9ae2818fbba831f))
- move terraform cache to base dir ([39980a6](https://github.com/bcgov/cas-registration/commit/39980a66a089aa65a22bd5504eca90b98fffc108))
- move tf init to pod manifest ([a421afe](https://github.com/bcgov/cas-registration/commit/a421afe650e904cd79dad9382664d2b2682a6609))
- mui autocomplete key spread nextjs error ([a9f1e42](https://github.com/bcgov/cas-registration/commit/a9f1e42b315f9e72a4966d07ba50a39210dc9f6a))
- multiple operators default none ([d37b216](https://github.com/bcgov/cas-registration/commit/d37b21680402e831d9d654c9c5d994e783e1fc66))
- multiple operators empty array bug ([3c569f5](https://github.com/bcgov/cas-registration/commit/3c569f58c62c7b32b935c8ddb4b88db72a899c03))
- multiple_operators_array field null bug ([0202d1d](https://github.com/bcgov/cas-registration/commit/0202d1d87815b34004ec867c8429bfd455d6d3ba))
- multiselect show correct saved values ([b9e4b0b](https://github.com/bcgov/cas-registration/commit/b9e4b0b7901d0ab74d9221d83cdb6d8e21db1f0d))
- multistep form header responsive mobile view ([677c806](https://github.com/bcgov/cas-registration/commit/677c8066ce3971f8077a2ae9f11c0d1236c9221c))
- operation put api save ([3d69ab2](https://github.com/bcgov/cas-registration/commit/3d69ab289c93e22c781145c3e123959065ed6c77))
- operation schema circular import error ([ecb85a5](https://github.com/bcgov/cas-registration/commit/ecb85a50996e485d592a3b5c11504e21847dea8e))
- pass form section titles to multistep header ([29b398c](https://github.com/bcgov/cas-registration/commit/29b398c5a4df7ab176dd40a1797b658a59b3e288))
- percentage ownership column max ([46cabfc](https://github.com/bcgov/cas-registration/commit/46cabfca638cc9a1cf4e8d6d8cbc2868fbaf21ba))
- province dropdowns not populating values ([d60fcef](https://github.com/bcgov/cas-registration/commit/d60fcef806771e99c0a17ad564fee1b534dac820))
- rebase breakage ([a65bca6](https://github.com/bcgov/cas-registration/commit/a65bca65aac4b8c9e2b8f49449e73567dc8ee3ac))
- remove empty field label from dom ([9023958](https://github.com/bcgov/cas-registration/commit/9023958d176901abc040528fc859ecc2599b077c))
- remove redundant breaks ([b5b2a9e](https://github.com/bcgov/cas-registration/commit/b5b2a9e6db56479605946f4f1a1105677a37f32c))
- remove redundant function and use getToken() ([446da02](https://github.com/bcgov/cas-registration/commit/446da0283b9f438b5bc42e788e3d097edbd809a8))
- remove selected options ([82da050](https://github.com/bcgov/cas-registration/commit/82da050f975ff870ae981e543ba520f7436f8f3e))
- rename functions named 'error' ([cc1c182](https://github.com/bcgov/cas-registration/commit/cc1c18289d26fbffa37786451c6c3f35a53402dd))
- return empty string for optional fields ([5053b73](https://github.com/bcgov/cas-registration/commit/5053b73e64d96317e47b14e669840f2b2836011b))
- review component success/error alert disappears ([5a8b790](https://github.com/bcgov/cas-registration/commit/5a8b79024bcb0a514f0be3c50c6dea5a6e43c3d3))
- save is_mailing_address for multiple operators ([983bb60](https://github.com/bcgov/cas-registration/commit/983bb601194360250a7f2ed063c226b8affe76bf))
- save operation has multiple operators question ([67033f3](https://github.com/bcgov/cas-registration/commit/67033f3260ec68e3918b95ef03fee0d47fd44b77))
- select widget label handling ([1e482e6](https://github.com/bcgov/cas-registration/commit/1e482e6baf25a2eb58a017e9f89720cdfce2e4e0))
- select widget placeholder showing when value selected ([a6162b3](https://github.com/bcgov/cas-registration/commit/a6162b37a53087dbd2999afb8a507a8c3c283776))
- set TF version to match package manager's latest version ([0aef18b](https://github.com/bcgov/cas-registration/commit/0aef18b05087b1f0c8334a957217e2a18a750bf5))
- show naics code instead of id ([fb36adf](https://github.com/bcgov/cas-registration/commit/fb36adf3b6863530b4b59f6c1dad538feec90c8e))
- smells ([8613680](https://github.com/bcgov/cas-registration/commit/8613680f8d479e399798825bcc557d5bdbe72632))
- test failing due to api change ([4523668](https://github.com/bcgov/cas-registration/commit/4523668c9080f6f48fa59fee69e65d47b7286d96))
- update initial migration file and remove redundant ones ([f000e5c](https://github.com/bcgov/cas-registration/commit/f000e5c43deb4cab4d4f0e8b3639a4f30c01d41d))
- update interface for DataGrid where context isn't required ([51241f2](https://github.com/bcgov/cas-registration/commit/51241f2b218a70cda582bb736936b3e397e0d75a))
- update job command to avoid confusion ([2f87e21](https://github.com/bcgov/cas-registration/commit/2f87e2180fc84f42a01ba44e03cd53ce1ce4cb04))
- update operations form idir protected routes ([bc23231](https://github.com/bcgov/cas-registration/commit/bc232318437f65c46f6f4559f1a41719107b6cc1))
- update routes for test deployment ([fc53220](https://github.com/bcgov/cas-registration/commit/fc53220aae5845bd1b566245a60a96c12fd0c83d))
- update service account display name to match expected ([89882d5](https://github.com/bcgov/cas-registration/commit/89882d5633b3d6849fdb5340d8d1029e73d0f6be))
- use 0 for create operator query param instead of string ([2de2304](https://github.com/bcgov/cas-registration/commit/2de2304edbf62075a67da1b415ac4a8739251e46))
- use chip for styling of status ([95dfcee](https://github.com/bcgov/cas-registration/commit/95dfcee4cac5f62f70e94548e67265543091cab2))
- use correct attribute for api fetch ([8f81ed8](https://github.com/bcgov/cas-registration/commit/8f81ed813c99b89099bc4a363057c3c5293fb900))
- use correct command ([4f12773](https://github.com/bcgov/cas-registration/commit/4f127737bb30e13f10abb5b4e6c1e6006c021b9f))
- use correct context ([f6cc262](https://github.com/bcgov/cas-registration/commit/f6cc2620e02a69305d8daaf5f8800aa28169dd70))
- use phone widget in application lead section ([af48103](https://github.com/bcgov/cas-registration/commit/af481037d97f2c07b98c39a6801a73a215f36183))
- user operator form response id ([c3365b7](https://github.com/bcgov/cas-registration/commit/c3365b75d184a9605153d62203df17c8064d0863))
- user operator province ([db08e78](https://github.com/bcgov/cas-registration/commit/db08e78c9fafe232075632655d772222b5d67fa0))
- user operator select page styling ([d1d5655](https://github.com/bcgov/cas-registration/commit/d1d5655a836a2f189b95b95041d1110ab3604079))
- user operator senior officer error ([222604f](https://github.com/bcgov/cas-registration/commit/222604f767649c3bfcb09768c9a813776c3cf4fe))
- user operator title ([9ced11d](https://github.com/bcgov/cas-registration/commit/9ced11d3c28faad96f197a74aeba7b1d04513bbf))

### Features

- add `FieldTemplateWithSubmitButton` component ([b8f830e](https://github.com/bcgov/cas-registration/commit/b8f830e060ed5bac657b8437036a1065088ee240))
- add a temp route to fetch user info ([b739723](https://github.com/bcgov/cas-registration/commit/b7397237c88ba50fca04aa789a3d80141fe39d2c))
- add action button to put status change to api ([5afca49](https://github.com/bcgov/cas-registration/commit/5afca491261df779b11aeac3587f2d805959204d))
- add api route for all UserOperators of an Operator ([0b76a13](https://github.com/bcgov/cas-registration/commit/0b76a13d6ed0dcf519853a576cda5cabbcb714f4))
- add api route for updating status of UO ([31f1368](https://github.com/bcgov/cas-registration/commit/31f13683cd7a4d67ff8231423569b94d79277277))
- add basic custom text and select widgets ([5189d42](https://github.com/bcgov/cas-registration/commit/5189d42ba06094a2b5ab3d5e817529402d8e9acd))
- add business_structure data model ([e09090c](https://github.com/bcgov/cas-registration/commit/e09090c65961fc4b6c35ebc40219e1cf5b229546))
- add canadian postal code validator ([b9b3f92](https://github.com/bcgov/cas-registration/commit/b9b3f92f120cc338d99b7adb2e3fbec1c868bc6f))
- add current user's id to verified by on status change ([7eebfef](https://github.com/bcgov/cas-registration/commit/7eebfef68e4585d30a555211e6adf07eebc5b313))
- add custom file widget ([7a4b3f6](https://github.com/bcgov/cas-registration/commit/7a4b3f6158662f6864fb480d3d5ef66346607b17))
- add custom form array add button label ([8bcb753](https://github.com/bcgov/cas-registration/commit/8bcb753040fe3edeaaf449f2fd652e8b93c8b34b))
- add custom mui widgets to rjsf form ([0f22358](https://github.com/bcgov/cas-registration/commit/0f2235843f12181facd76baa4aebb29b55d03f07))
- add custom titles to user operator form ([6828090](https://github.com/bcgov/cas-registration/commit/68280909d071609833470bdce62e75f93eb3cd2a))
- add data fetch and pre-formatted display to user's page ([1b928a4](https://github.com/bcgov/cas-registration/commit/1b928a4361a2d341ecf79e29c6f007b8cf4d0879))
- add dismiss button to review alert ([be03c79](https://github.com/bcgov/cas-registration/commit/be03c799174de6d656a30928f93689ec3cdfe71e))
- add email and url widgets ([e0fb6d1](https://github.com/bcgov/cas-registration/commit/e0fb6d18e3c7541694cafeb5c20782f311dde145))
- add endpoint to handle new operator and user-operator request ([4af7778](https://github.com/bcgov/cas-registration/commit/4af77785c240fc50e3111fad6878eb7caefbd229))
- add endpoints to create operator for prime admin request ([6f5cf95](https://github.com/bcgov/cas-registration/commit/6f5cf95908ce40114a98211665a5c1ebb05d5513))
- add error boundary component ([82782bb](https://github.com/bcgov/cas-registration/commit/82782bbea395231d8afbb3a06625ebe1f1eaf202))
- add error state to inline field template ([f0330c3](https://github.com/bcgov/cas-registration/commit/f0330c36acfee8b036257e2abf8f47a8e9c10e60))
- add formats to email and url fields ([c35bb78](https://github.com/bcgov/cas-registration/commit/c35bb78bbe66d911e4f2aac247862285bbb1df8a))
- add generic mui modal ([f55b23e](https://github.com/bcgov/cas-registration/commit/f55b23e6ab7b3d4461e639a6bdd8f06311cc60fb))
- add max number 100 for percentage fields ([912a085](https://github.com/bcgov/cas-registration/commit/912a085340f8a5f32fa64d5c913f1744e3945edb))
- add max number to number fields ([ff3f2c0](https://github.com/bcgov/cas-registration/commit/ff3f2c0089c76ff422ce25edcc5172f781a88f49))
- add mui component styles to theme ([2918857](https://github.com/bcgov/cas-registration/commit/29188571ea426ddd54282f4b451238f6b32b3d3c))
- add multiple operators schema ([115cf5c](https://github.com/bcgov/cas-registration/commit/115cf5c4596efe685f32ce2a06b7b9810f10a723))
- add multiple_operator model and schema ([45ae21b](https://github.com/bcgov/cas-registration/commit/45ae21b1c501fa410088ad6e3701ed69366fed73))
- add multiselect widget ([1478e28](https://github.com/bcgov/cas-registration/commit/1478e286ca9fc563ea340e4e46dd2f38a9c03d34))
- add multistep header ([5d78acb](https://github.com/bcgov/cas-registration/commit/5d78acb5bdc0b146ef2656d38d87047bc93a846c))
- add operations form business type widget ([58a4832](https://github.com/bcgov/cas-registration/commit/58a4832d321d15bb095771b9430f47f0867814cc))
- add phone field validation ([e9cc9a2](https://github.com/bcgov/cas-registration/commit/e9cc9a27eb5a50296a9a4b7c3b31f32e7fc19c78))
- add postal code widget ([ad1b55c](https://github.com/bcgov/cas-registration/commit/ad1b55cdc432ba326ae16e26f866068557e61a09))
- add required fields to multiple operators form ([a72799b](https://github.com/bcgov/cas-registration/commit/a72799b4c087701749e37f343760473e76ae1ec6))
- add review component confirmation modal ([24f904f](https://github.com/bcgov/cas-registration/commit/24f904f1be5e6779bc124483de03ca089d22e61f))
- add rjsf phone widget ([bf4d070](https://github.com/bcgov/cas-registration/commit/bf4d0709ea1d0895d420cc9d30fd3620cbbb33c2))
- add status change column logic to user dataGrid ([5ed0eb4](https://github.com/bcgov/cas-registration/commit/5ed0eb4cf2e5caface9dcfdb76eb1c859cfa9b32))
- add tailwind global link colour override ([410877e](https://github.com/bcgov/cas-registration/commit/410877efbcaabb893b700584731a0a45871d16d1))
- add user operator id to Create Operation ([730233f](https://github.com/bcgov/cas-registration/commit/730233f165b2234888f79a36a6d16c17cebf375e))
- add widget error states ([425f485](https://github.com/bcgov/cas-registration/commit/425f485397c11d252dd11b99b02042a28570787c))
- center main content to align with header and footer ([645d810](https://github.com/bcgov/cas-registration/commit/645d810937b1279d598ab51b1c3dbaace5e9a9bb))
- change default operation status and add submit argument ([294ccce](https://github.com/bcgov/cas-registration/commit/294ccce0d5f5c5f82209fcba21fc930be8f0ccbd))
- create multi step button component ([40de665](https://github.com/bcgov/cas-registration/commit/40de6653a2595a46bad076179c168b4091ed2306))
- display error message in inline field template ([f43271e](https://github.com/bcgov/cas-registration/commit/f43271e65755dd4cb548b6d7bbe78d4b319f563d))
- fetch all UserOperators waiting for status from Operators of Admin ([25eaae6](https://github.com/bcgov/cas-registration/commit/25eaae655bba52c19d750afe215dce8abd691309))
- fetch business structure data and pass to operations schema ([bc10d3a](https://github.com/bcgov/cas-registration/commit/bc10d3a59617e27a5a77956d4c855c2cb5d41fc8))
- filter out user's own id from dataGrid ([d1aef31](https://github.com/bcgov/cas-registration/commit/d1aef3157644aaa914bbdf3e6f3ced3b5987648f))
- force calling code on phone widget ([03a22e3](https://github.com/bcgov/cas-registration/commit/03a22e3cd519c0986542f59f1ccd48bc0d28aa2c))
- format fetch into DataGrid ([1f7e629](https://github.com/bcgov/cas-registration/commit/1f7e6290d2fa30cd0c7ac74d354f1b704f8af672))
- improve form responsive layout ([0bd8830](https://github.com/bcgov/cas-registration/commit/0bd8830e0f36520b1350d662bc4e3ce64f976bf0))
- make `UserOperatorForm` a multi-step form ([00974cb](https://github.com/bcgov/cas-registration/commit/00974cb0d39fc00a4dfa85ec7c7974cf104397b4))
- mo_business_structure field is required ([d662493](https://github.com/bcgov/cas-registration/commit/d662493ce823b21c7b396b20aa9cbc173b89db2a))
- New User Form & Endpoints ([fc4e248](https://github.com/bcgov/cas-registration/commit/fc4e24856dc63a37e6434bff8c0d1d4771f5c8b5))
- remove number input arrows globally ([23cf257](https://github.com/bcgov/cas-registration/commit/23cf2576abfd5b28fe8d65c415a9adc6f8022817))
- remove use client ([4c1b8a0](https://github.com/bcgov/cas-registration/commit/4c1b8a01d5a6ce36a0543be0a8c4747e39b3e1a8))
- return operation row id from create_operation ([90b7c8d](https://github.com/bcgov/cas-registration/commit/90b7c8d4959dc6a5e507552a917ca3eb4857e48e))
- rjsf set number input based on field type ([fa14391](https://github.com/bcgov/cas-registration/commit/fa14391cacd174f70ca8d220a21d92ef1902d074))
- rjsf transform error messages ([a4c8746](https://github.com/bcgov/cas-registration/commit/a4c87468e5c4c5e6b8c36d8f45d2534da77b2e90))
- role protected app routes ([c3633bf](https://github.com/bcgov/cas-registration/commit/c3633bf83e903d56370eb882dbfd5154e3e6d589))
- save has_multiple_operators ([a86609d](https://github.com/bcgov/cas-registration/commit/a86609d11fdde09da3359a87e37da635157a5b45))
- save multiple operator is mailing address ([f3279a9](https://github.com/bcgov/cas-registration/commit/f3279a97ee0d9fb757343678666481ac0b8abda0))
- save multiple operators array data ([124a874](https://github.com/bcgov/cas-registration/commit/124a87446078c29f5fa5cf627d5df29e0dd7aa7e))
- set max page width and center header and footer ([287f553](https://github.com/bcgov/cas-registration/commit/287f5538cf70dc4fc17bc0bdcf5b2927714595f4))
- set max page width and center header and footer ([f43c9af](https://github.com/bcgov/cas-registration/commit/f43c9af3814ab3cf636a139ed2cbef20758a3917))
- style multiple operators form section ([08e2b9b](https://github.com/bcgov/cas-registration/commit/08e2b9bd946dc75da9f06ca78c3fc62af2e23faa))
- style operations submission page ([3fc8cda](https://github.com/bcgov/cas-registration/commit/3fc8cda8a43c19b9584f53a3dab6fe7dba154621))
- subsequent user can request access to operator ([741064b](https://github.com/bcgov/cas-registration/commit/741064b58c6cdd3b43387bbe973421bed6f6abfd))
- update prime admin request access flow based on the design ([d065c62](https://github.com/bcgov/cas-registration/commit/d065c62878de3b8ffd942f221bfbea74241f13e0))
- update select operator page and form ([7687f86](https://github.com/bcgov/cas-registration/commit/7687f86b190683700615525e41b870433216dcca))
- user can add application lead ([ca468d2](https://github.com/bcgov/cas-registration/commit/ca468d2d5a7acebe5c5594fc34c9722d3cc1e9c8))

### Reverts

- Revert "chore: intentionally breaking check migrations in CI" ([5524c87](https://github.com/bcgov/cas-registration/commit/5524c877bc697ead650a3caa378017877f6707de))

# 0.1.0-alpha-1 (2023-11-09)

### Bug Fixes

- convert jest.config to mjs for NextJS ([eb67a5e](https://github.com/bcgov/cas-registration/commit/eb67a5e9ba9c49f9eb61ef0b776f28e4057af799))
- fixup add missing fields to User model ([8aa3074](https://github.com/bcgov/cas-registration/commit/8aa30744ee16c9ca5e62513f76afe292fc8e1148))
- move instance modification into setup ([0db361c](https://github.com/bcgov/cas-registration/commit/0db361cfc6bbb9afb08fc594caf8786d78e076c6))
- update field name to match migrated field ([5648305](https://github.com/bcgov/cas-registration/commit/5648305eb08fd8b6f31fe2a7d5bc479c7ee71887))

### Features

- add API endpoints for prime admin to request access ([622f51a](https://github.com/bcgov/cas-registration/commit/622f51a67b9fc9d573535a3e901c3b69712fec4a))
- add initial codeql workflow ([8b84b30](https://github.com/bcgov/cas-registration/commit/8b84b30d4a41ab7f780b93ef45573f476d275d71))
- add playwright tests to CI ([1384021](https://github.com/bcgov/cas-registration/commit/138402114db08487c89ffc4478e8c2b0faca1040))
- add select operator and access request API endpoints ([4fb1a1a](https://github.com/bcgov/cas-registration/commit/4fb1a1a378b79e4a0d42306f94ec6e83b0c99e23))
- add select operator and access request pages ([3b8c877](https://github.com/bcgov/cas-registration/commit/3b8c8778b40e8b7d2b2ec28dc0b8a9f15f10e5b3))
- add user-operator request access form ([080360a](https://github.com/bcgov/cas-registration/commit/080360a98ce0db7b3858852ffef1036e755000d1))
- added initial build push workflow ([2c0ffb6](https://github.com/bcgov/cas-registration/commit/2c0ffb64e09f511c11657363c325538b6a40c09a))
- added initial owasp scan workflow ([1a7ba6d](https://github.com/bcgov/cas-registration/commit/1a7ba6de56f2842356fd9aa303e0cb3991740277))
- added initial pre-commit workflow ([152d598](https://github.com/bcgov/cas-registration/commit/152d598fb2911719d627304a483893de1d245859))
- added initial sonarcloud workflow ([587d7cb](https://github.com/bcgov/cas-registration/commit/587d7cb7e6a7d00832b9e404b5e8916f22d5b822))
- added initial test.yaml file ([4ac8785](https://github.com/bcgov/cas-registration/commit/4ac8785ce97ca9528d3e77fa4fff97357e8058c7))
- added initial trivy container workflow ([4358b15](https://github.com/bcgov/cas-registration/commit/4358b15b2b1699d9952d9f69dc0b07df7ff59701))
- added initial trivy repo workflow ([1f5bc12](https://github.com/bcgov/cas-registration/commit/1f5bc12df7502990d3ad382f40c6a7576aa899f1))
- added pre-commit config file ([05c4c15](https://github.com/bcgov/cas-registration/commit/05c4c155d36c4e885fff0380e06f9ca28b2544f4))
- adding local-app-run action.yml ([8ee6e03](https://github.com/bcgov/cas-registration/commit/8ee6e039c9e6122211ff85e5961c9933b436b48f))
- create first migration ([3bc1878](https://github.com/bcgov/cas-registration/commit/3bc1878a4d8ab453f4b3aceacb01d9801cfee0ad))
- initial docker build workflow ([0ced76e](https://github.com/bcgov/cas-registration/commit/0ced76e34d193ee40c46ec10e380b643c56fa381))
- io user requests access to be prime admin for Operator pages ([a41c075](https://github.com/bcgov/cas-registration/commit/a41c07555cb2abb38dcf96315aa2d9344cd4904b))
- updated pre-commit ([e878a3c](https://github.com/bcgov/cas-registration/commit/e878a3c04a479b278309711d7a858eb418f3c4e8))

### Reverts

- Revert "chore: temporarily mock operator id" ([ca26952](https://github.com/bcgov/cas-registration/commit/ca269523d140e7260e0a6551be937432ab8f4bf4))
- Revert "chore: experiment with openapi-typescript-codegen" ([aef4b8e](https://github.com/bcgov/cas-registration/commit/aef4b8e9373c2dcdd408efe865c2165d54c574a5))
- Revert "chore: debug CI with tmate" ([0731f54](https://github.com/bcgov/cas-registration/commit/0731f5415f621b1a53757fae419b03d87db5881f))
