# Changelog

## [1.36.0](https://github.com/knocklabs/knock-python/compare/v1.35.0...v1.36.0) (2026-12-18)


### Features

* Bulk set preferences now accepts a persistence strategy, merge or replace (v0.1.1872) ([0c4a341](https://github.com/knocklabs/knock-python/commit/0c4a341ecf360a1a95f3ccb7f1de813173b0fa89))

## [1.35.0](https://github.com/knocklabs/knock-python/compare/v1.34.0...v1.35.0) (2026-12-15)


### Features

* Trigger workflow calls accept an optional idempotency-key header (v0.1.1868) ([b0b97b4](https://github.com/knocklabs/knock-python/commit/b0b97b4897762f16061e2dcb5f96a32e68152acf))
* update api spec to v0.1.1867 ([1cdb76a](https://github.com/knocklabs/knock-python/commit/1cdb76a6970dca2e1a1851844da6676e2b56d45a))

## [1.34.0](https://github.com/knocklabs/knock-python/compare/v1.33.0...v1.34.0) (2026-12-04)


### Features

* Add cursor paging and page size when listing audience members (v0.1.1862) ([e8a5c01](https://github.com/knocklabs/knock-python/commit/e8a5c01d2ed31084faad0992ca969339e74ebef6))
* Filter and read workflow recipient runs with the new exited status (v0.1.1835) ([d2cc8f3](https://github.com/knocklabs/knock-python/commit/d2cc8f3afdbb572ce532ce6740ddd9aac833aac3))


### Bug Fixes

* List members response page info reshaped, breaking existing parsers (v0.1.1864) ([6cd0ebc](https://github.com/knocklabs/knock-python/commit/6cd0ebcaf0a292cc9405db40edfbf9bf96037042))

## [1.33.0](https://github.com/knocklabs/knock-python/compare/v1.32.0...v1.33.0) (2026-10-20)


### Features

* List users can now be sorted with the optional order parameter (v0.1.1783) ([ab27c05](https://github.com/knocklabs/knock-python/commit/ab27c05bbbf1b96beeb90ad525fd7b82e1f565aa))

## [1.32.0](https://github.com/knocklabs/knock-python/compare/v1.31.0...v1.32.0) (2026-10-19)


### Features

* List users can now be sorted with the new order parameter (v0.1.1781) ([272fa09](https://github.com/knocklabs/knock-python/commit/272fa092de565c2465af035c7a88efdb42fe0ae5))
* update api spec to v0.1.1757 ([567c675](https://github.com/knocklabs/knock-python/commit/567c675ea927f9e62ba67d95fe7b5a3e1228c303))
* update api spec to v0.1.1759 ([7efb990](https://github.com/knocklabs/knock-python/commit/7efb990ed7a11f79e415680dc1f7c7484240e10d))
* update api spec to v0.1.1760 ([646f34d](https://github.com/knocklabs/knock-python/commit/646f34d6108f7479713d36560b993927d6d809f6))


### Bug Fixes

* Messages now report branch path, and listUsers no longer accepts the order parameter (v0.1.1782) ([50a33bd](https://github.com/knocklabs/knock-python/commit/50a33bde907326d46bdfa8f77e8114ce671e9b83))

## [1.31.0](https://github.com/knocklabs/knock-python/compare/v1.30.0...v1.31.0) (2026-09-17)


### Features

* update api spec to v0.1.1694 ([d825b44](https://github.com/knocklabs/knock-python/commit/d825b44b5357ad41774ee0a7d82a02b582d85bb3))
* update api spec to v0.1.1696 ([4ec11fb](https://github.com/knocklabs/knock-python/commit/4ec11fbb72eff14b57795b083f98d16aae129cc3))
* update api spec to v0.1.1697 ([94ecc3d](https://github.com/knocklabs/knock-python/commit/94ecc3de3efe22396b341f5fb24d242664a6c8e1))
* update api spec to v0.1.1698 ([f7caeb0](https://github.com/knocklabs/knock-python/commit/f7caeb0e9089adef760ea5fcb07a23834fdd49a2))
* update api spec to v0.1.1699 ([448fc26](https://github.com/knocklabs/knock-python/commit/448fc26f1e14a62b0a449a24518b1d762f168a20))
* update api spec to v0.1.1707 ([091c759](https://github.com/knocklabs/knock-python/commit/091c7597a4008196019afd6ca12e54614d0031bd))
* update api spec to v0.1.1712 ([dc4bf10](https://github.com/knocklabs/knock-python/commit/dc4bf10a0d05f0e6c76505d03337fefb7034d1de))

## [1.30.0](https://github.com/knocklabs/knock-python/compare/v1.29.0...v1.30.0) (2026-09-03)


### Features

* **stlc:** refresh API stainless config with stlc autoconfig ([abb4161](https://github.com/knocklabs/knock-python/commit/abb4161694492ac2660c3287fa8653be1734cf37))
* update api spec to v0.1.1599 ([3cb081a](https://github.com/knocklabs/knock-python/commit/3cb081ae1705d1d32d7fde5d03435a172aef7def))
* update api spec to v0.1.1605 ([770c796](https://github.com/knocklabs/knock-python/commit/770c79682e1bbb22e4d9d42f07e301af5ee428c8))
* update api spec to v0.1.1607 ([0029a7a](https://github.com/knocklabs/knock-python/commit/0029a7a9c6d6ed7a5f08f35749d89c23c4801f82))
* update api spec to v0.1.1608 ([7466ad0](https://github.com/knocklabs/knock-python/commit/7466ad013c151d62a600a4e0932957f12547cb55))
* update api spec to v0.1.1609 ([1b03b98](https://github.com/knocklabs/knock-python/commit/1b03b98ef5d0769f923dda54b8c6a47dc8296092))
* update api spec to v0.1.1610 ([0151195](https://github.com/knocklabs/knock-python/commit/0151195d173cc3bdc64834b6472b75c33a49c4ab))
* update api spec to v0.1.1611 ([e972c97](https://github.com/knocklabs/knock-python/commit/e972c97dcc86df51cad8409f6a674f624ec308e1))
* update api spec to v0.1.1614 ([42280f7](https://github.com/knocklabs/knock-python/commit/42280f731a218f6a5bc79b0c52ce70ae105cd604))
* update api spec to v0.1.1616 ([6e81220](https://github.com/knocklabs/knock-python/commit/6e81220428584f1ceca1f56d5212e610a3c884fa))
* update api spec to v0.1.1617 ([e5338e4](https://github.com/knocklabs/knock-python/commit/e5338e4e8cd7ae1c9cb95f3c0da4d9436429225f))
* update api spec to v0.1.1618 ([a9dd652](https://github.com/knocklabs/knock-python/commit/a9dd652dc86ec7f3b769895f45a0e7306633c0b6))
* update api spec to v0.1.1624 ([542f49a](https://github.com/knocklabs/knock-python/commit/542f49af747b36ae4e0d3acf88f4a051548663ab))
* update api spec to v0.1.1627 ([c560708](https://github.com/knocklabs/knock-python/commit/c5607085db740bfc337ba954151c694711fd8ddb))
* update api spec to v0.1.1629 ([8f6488c](https://github.com/knocklabs/knock-python/commit/8f6488c70c1a85fc51c05971f7ed567e66ff7476))
* update api spec to v0.1.1630 ([d31a21a](https://github.com/knocklabs/knock-python/commit/d31a21a2b47d6a555954035e268653d8cf09e919))
* update api spec to v0.1.1631 ([09dc86e](https://github.com/knocklabs/knock-python/commit/09dc86ef1d1e40fd6e23dd9ed6d09f49e3713ff9))
* update api spec to v0.1.1632 ([78d9dc1](https://github.com/knocklabs/knock-python/commit/78d9dc1d5fcd9bda2ce0c83b740d4a1971d7f33d))
* update api spec to v0.1.1636 ([72bca71](https://github.com/knocklabs/knock-python/commit/72bca71f87f1e03c508f4d38c0f3db7a89d6e8e1))
* update api spec to v0.1.1640 ([81c4f5c](https://github.com/knocklabs/knock-python/commit/81c4f5c285e7922d563e5640dc507b27c1d62ba8))
* update api spec to v0.1.1641 ([ffa265c](https://github.com/knocklabs/knock-python/commit/ffa265c57d7f8b197c77281e542e3f2781488171))
* update api spec to v0.1.1642 ([d8323ed](https://github.com/knocklabs/knock-python/commit/d8323ed8e332714e45fb164194db3e2695c11b3f))
* update api spec to v0.1.1644 ([28c426e](https://github.com/knocklabs/knock-python/commit/28c426eaea3f890b8f70628145eaeac72bfa0c7a))
* update api spec to v0.1.1649 ([19989f9](https://github.com/knocklabs/knock-python/commit/19989f96dffb463e87c7c0c1ee022191b2e1c30a))
* update api spec to v0.1.1651 ([e49efb6](https://github.com/knocklabs/knock-python/commit/e49efb6ea5d6f9dbedb47cb9c5db38cbb843b4a2))
* update api spec to v0.1.1661 ([e22d388](https://github.com/knocklabs/knock-python/commit/e22d388239dca54f4d735ee3bad1a6d41a8b98ce))
* update api spec to v0.1.1662 ([83a7864](https://github.com/knocklabs/knock-python/commit/83a7864c39a18269fa55b36bde9126f092ff8176))
* update api spec to v0.1.1664 ([373c38d](https://github.com/knocklabs/knock-python/commit/373c38d10b4e1ffbe67266dd5107d01663dee9e5))
* update api spec to v0.1.1667 ([0ab1d46](https://github.com/knocklabs/knock-python/commit/0ab1d46aa5e4b61ae52950dbcc7d8590133e2732))
* update api spec to v0.1.1683 ([bbf5a1f](https://github.com/knocklabs/knock-python/commit/bbf5a1f53e380d68b4ac949998c643452b3ca0d6))
* update api spec to v0.1.1686 ([791061a](https://github.com/knocklabs/knock-python/commit/791061a73ef760acc958470f2099994699433dec))
* update api spec to v0.1.1687 ([e5fe5b5](https://github.com/knocklabs/knock-python/commit/e5fe5b5b6911eb968970d0f2d0b42017e925d40e))


### Chores

* forward SDK_WRITE_TOKEN to the back-sync workflow ([b13a198](https://github.com/knocklabs/knock-python/commit/b13a198c47fb29f198782b4676ab1fa6eaa4215a))

## [1.29.0](https://github.com/knocklabs/knock-python/compare/v1.28.0...v1.29.0) (2026-07-16)


### Features

* set publish release settings ([4e5e410](https://github.com/knocklabs/knock-python/commit/4e5e410e41aa6e24e7bba94b621889de9b4b6f03))
* set up stlc automation workflows/actions ([9bc1ee9](https://github.com/knocklabs/knock-python/commit/9bc1ee9075f4abc42e4ad0bdf288f7867f4a3960))
* update api spec to v0.1.1592 ([811942f](https://github.com/knocklabs/knock-python/commit/811942f7b592c7107c9d42fc46f69fad196d2e42))
* update api spec to v0.1.1593 ([fb90abd](https://github.com/knocklabs/knock-python/commit/fb90abd95144784b2c1045f0c51da94c575f2e57))
* update api spec to v0.1.1594 ([e27cff3](https://github.com/knocklabs/knock-python/commit/e27cff344178f9ebae3ef86c833e07753288c2c9))


### Chores

* trivial test changes ([d3d2e08](https://github.com/knocklabs/knock-python/commit/d3d2e0873553cb2540718037072bf245c3879390))

## 1.28.0 (2026-07-13)

Full Changelog: [v1.27.0...v1.28.0](https://github.com/knocklabs/knock-python/compare/v1.27.0...v1.28.0)

### Features

* **api:** api update ([bc56177](https://github.com/knocklabs/knock-python/commit/bc561777d5c8f3bb1cb91058832749e699166b39))
* **api:** api update ([50e8cf9](https://github.com/knocklabs/knock-python/commit/50e8cf9a77e08af8598dec81b0b569f370fef9e0))

## 1.27.0 (2026-07-02)

Full Changelog: [v1.26.0...v1.27.0](https://github.com/knocklabs/knock-python/compare/v1.26.0...v1.27.0)

### Features

* **api:** api update ([1d45388](https://github.com/knocklabs/knock-python/commit/1d45388d4a81f16dc6bb309c1fa1269695829d41))
* **api:** api update ([925e91e](https://github.com/knocklabs/knock-python/commit/925e91edb81684491556ca72133b1ee17cfdd82f))

## 1.26.0 (2026-06-29)

Full Changelog: [v1.25.0...v1.26.0](https://github.com/knocklabs/knock-python/compare/v1.25.0...v1.26.0)

### Features

* **api:** api update ([c4fc2df](https://github.com/knocklabs/knock-python/commit/c4fc2df8327f44f10823ba20f361d42e1c98f5fd))
* **api:** api update ([e81b283](https://github.com/knocklabs/knock-python/commit/e81b283f0a2ece6369dc5b1ba0bd6e6410cb433d))
* **api:** api update ([63378d1](https://github.com/knocklabs/knock-python/commit/63378d10a51e7f7dceeab05d7dd98015f143852f))
* **api:** api update ([ca1f597](https://github.com/knocklabs/knock-python/commit/ca1f59724d1643bf5f863d7b030c05ddddc0dd8f))
* **api:** api update ([ac2b316](https://github.com/knocklabs/knock-python/commit/ac2b316b3b0436305d61e147d438b21189c7603f))
* **api:** api update ([98cab8e](https://github.com/knocklabs/knock-python/commit/98cab8e55b0c27929c8ed10655aefedb8d56ccca))
* **api:** api update ([ea6a7b2](https://github.com/knocklabs/knock-python/commit/ea6a7b20b8b6945407270414c377e0d0cacbe549))
* **api:** api update ([c4e760e](https://github.com/knocklabs/knock-python/commit/c4e760e67d085de8b0e468a2e98775f4ab93bd66))
* **api:** api update ([43412da](https://github.com/knocklabs/knock-python/commit/43412da962d2521710dd41058bd4c5074d17e3d1))
* **api:** api update ([edbcb15](https://github.com/knocklabs/knock-python/commit/edbcb1532aa9d87d505c0ebc5980da3d04fbb0dd))
* **api:** api update ([8f3a9d1](https://github.com/knocklabs/knock-python/commit/8f3a9d18b69e5c5fd84bec640a634c3f7ac4f823))
* **api:** api update ([75bdef9](https://github.com/knocklabs/knock-python/commit/75bdef9bb327961a6ca2e5f77339b49deaaa0c1d))
* **api:** api update ([84f04fa](https://github.com/knocklabs/knock-python/commit/84f04fa741708c52e808d0a9d16ecef51e8b9278))
* **api:** api update ([385770f](https://github.com/knocklabs/knock-python/commit/385770f1fa876f3214c4d81994c13b7b2ba3c757))
* **api:** api update ([0759719](https://github.com/knocklabs/knock-python/commit/0759719e28f705d6d77d25a1cd34463db0e5e43b))
* **api:** api update ([f53e71f](https://github.com/knocklabs/knock-python/commit/f53e71fc4c49e6a45666986f809404870325e453))
* **api:** api update ([da1eebd](https://github.com/knocklabs/knock-python/commit/da1eebdadd17a6e62b69bd0187d8098af18ba02f))
* **api:** api update ([cc4aff9](https://github.com/knocklabs/knock-python/commit/cc4aff98cc1b0213a1215c7751da5383f17ef533))
* **api:** api update ([d01a71b](https://github.com/knocklabs/knock-python/commit/d01a71b3d70e2d41c7699ebf46c71c805aa04a36))
* **api:** api update ([ff11bb4](https://github.com/knocklabs/knock-python/commit/ff11bb4724ba4cbb1d7da0e962c16dfa6202cdc2))
* **api:** api update ([45246a0](https://github.com/knocklabs/knock-python/commit/45246a08de7846278ecf8c628e983f323135030e))
* **api:** api update ([f056999](https://github.com/knocklabs/knock-python/commit/f056999c633a20387c7c3ca0d03e6896398bf354))
* **api:** api update ([d587784](https://github.com/knocklabs/knock-python/commit/d58778468a31d3f085c5b75eeca367d3f69c1694))
* **api:** api update ([72ae353](https://github.com/knocklabs/knock-python/commit/72ae353d7114cf54164169db4623aeb0964485c1))
* **api:** api update ([08f1af8](https://github.com/knocklabs/knock-python/commit/08f1af8a783072188da2bf1301fa3fad2b599271))
* **api:** api update ([6b7bf04](https://github.com/knocklabs/knock-python/commit/6b7bf04ce3367a43fd7190d739ac07ac0e4540db))
* **api:** api update ([4ade4a7](https://github.com/knocklabs/knock-python/commit/4ade4a73e6121f40677e6e497e7979ef3769ab6d))
* **api:** api update ([39e6add](https://github.com/knocklabs/knock-python/commit/39e6add4ed39335399c26b1c87968bf68709330f))
* **api:** api update ([0c514bf](https://github.com/knocklabs/knock-python/commit/0c514bf839ee8134227869b00cf52fb07deeeae6))
* **api:** api update ([c3f2f4a](https://github.com/knocklabs/knock-python/commit/c3f2f4a2e93139c627d3745ea4eb7f5142f3153b))
* **internal/types:** support eagerly validating pydantic iterators ([b128ac3](https://github.com/knocklabs/knock-python/commit/b128ac31c39b01c758eabda4003373c513f59138))
* support setting headers via env ([e22462b](https://github.com/knocklabs/knock-python/commit/e22462bd64af8c7ddaa8e84c76aca28e411d9734))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([04b3154](https://github.com/knocklabs/knock-python/commit/04b3154865a445887eb791b9c94d2c3586eadf3a))
* **types:** avoid type-checker errors on params with additional properties ([5f69bb9](https://github.com/knocklabs/knock-python/commit/5f69bb911914f0ca3687ce5fe5ebf4a2d0aae2d6))
* use correct field name format for multipart file arrays ([4d33037](https://github.com/knocklabs/knock-python/commit/4d33037881f97e2b3e99892b31af059ae22c4bb8))


### Chores

* **internal:** reformat pyproject.toml ([8e64806](https://github.com/knocklabs/knock-python/commit/8e6480650f67a83f923f45485ff2f0d79e719d0b))

## 1.25.0 (2026-04-23)

Full Changelog: [v1.24.1...v1.25.0](https://github.com/knocklabs/knock-python/compare/v1.24.1...v1.25.0)

### Features

* **api:** added new unset preferences methods ([519404b](https://github.com/knocklabs/knock-python/commit/519404bee37ce267e3e43ef65067c8172f95219f))
* **api:** api update ([69bb5b7](https://github.com/knocklabs/knock-python/commit/69bb5b7b9aba93811ba0faee5b6a068332faf86e))
* **api:** api update ([8d2a780](https://github.com/knocklabs/knock-python/commit/8d2a780c8ddbd78858570bb97a5907f34329d5fd))
* **api:** api update ([f0c9120](https://github.com/knocklabs/knock-python/commit/f0c9120cefcd5905de5b0a208ae1bc5b35452acd))
* **api:** api update ([5d9ba46](https://github.com/knocklabs/knock-python/commit/5d9ba46e6ab6200bba7d6a7fed0f87582b2ad34e))
* **api:** skip tests for 2 endpoints in 2 languages ([a36266c](https://github.com/knocklabs/knock-python/commit/a36266c02d2574422a9f2f0d8b3de5b9a2ce8b17))
* **internal:** implement indices array format for query and form serialization ([e7db532](https://github.com/knocklabs/knock-python/commit/e7db532103b42156c58ea021d78ae97f71b8c0bd))
* **KNO-12791:** Add workflow recipient run APIs ([10be0e6](https://github.com/knocklabs/knock-python/commit/10be0e64f3623ac7e17c0db4fd1c6b45eb505ed5))


### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([b94df51](https://github.com/knocklabs/knock-python/commit/b94df5190b4c56bc70d87a8d5c10817a5c6e4ba8))
* **deps:** bump minimum typing-extensions version ([3faab94](https://github.com/knocklabs/knock-python/commit/3faab948d5ae4297d7c35150545d843e0c34f427))
* ensure file data are only sent as 1 parameter ([05206e0](https://github.com/knocklabs/knock-python/commit/05206e0e5f9c871bd9dac1b14f457df734da26ed))
* sanitize endpoint path params ([5615d9e](https://github.com/knocklabs/knock-python/commit/5615d9e295147ff3a2321ca06222d2f04c875e30))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([b742a9f](https://github.com/knocklabs/knock-python/commit/b742a9fab9d76f56b6081fb6bc5a2b356676a67b))


### Chores

* **ci:** skip lint on metadata-only changes ([64c3c93](https://github.com/knocklabs/knock-python/commit/64c3c93d337ee63ea4b81c23bbefd9d7c12a7e7b))
* **internal:** more robust bootstrap script ([6f7de4e](https://github.com/knocklabs/knock-python/commit/6f7de4e88c3f990e94753a8c347cc72a509acca0))
* **internal:** tweak CI branches ([4c01647](https://github.com/knocklabs/knock-python/commit/4c016474b315185a18ec577ea79e0b3115607dd3))
* **internal:** update gitignore ([e5e89f5](https://github.com/knocklabs/knock-python/commit/e5e89f5f97e9170e602a836907a68987756b82f8))
* **tests:** bump steady to v0.19.4 ([1b211c0](https://github.com/knocklabs/knock-python/commit/1b211c0a547eff991969ddfb57418b9797cb5f10))
* **tests:** bump steady to v0.19.5 ([a0638b5](https://github.com/knocklabs/knock-python/commit/a0638b570e32ab0db5028d1e5ab4f24da80bee7b))
* **tests:** bump steady to v0.19.6 ([f09d000](https://github.com/knocklabs/knock-python/commit/f09d000d0185189f1134f655cf96f522c59dfd24))
* **tests:** bump steady to v0.19.7 ([973f8be](https://github.com/knocklabs/knock-python/commit/973f8bec907c1b613f410dd36711d171d43e97ef))
* **tests:** bump steady to v0.20.1 ([ddb0590](https://github.com/knocklabs/knock-python/commit/ddb05902d4de62871a6574566fcc263d97b5057c))
* **tests:** bump steady to v0.20.2 ([17eac93](https://github.com/knocklabs/knock-python/commit/17eac9319d41e7978dc3b2e201bb843ad3eb7f23))
* **tests:** bump steady to v0.22.1 ([726ca11](https://github.com/knocklabs/knock-python/commit/726ca11ad213e6b2c947ebf5931491dfdf440d01))


### Documentation

* improve examples ([c47c485](https://github.com/knocklabs/knock-python/commit/c47c4853030bb13ffc641094d76ef223507a884a))


### Refactors

* **tests:** switch from prism to steady ([29d5c77](https://github.com/knocklabs/knock-python/commit/29d5c776dae1ed8712a0d5514f48ee0fe6afda14))

## 1.24.1 (2026-03-16)

Full Changelog: [v1.24.0...v1.24.1](https://github.com/knocklabs/knock-python/compare/v1.24.0...v1.24.1)

### Bug Fixes

* **pydantic:** do not pass `by_alias` unless set ([0354401](https://github.com/knocklabs/knock-python/commit/035440138f517318906cf5e746e24ecdcb1bb86b))

## 1.24.0 (2026-03-13)

Full Changelog: [v1.23.0...v1.24.0](https://github.com/knocklabs/knock-python/compare/v1.23.0...v1.24.0)

### Features

* **api:** api update ([641df79](https://github.com/knocklabs/knock-python/commit/641df79ea7e3b597eab9e4d253f7b3074cfa59f5))

## 1.23.0 (2026-03-12)

Full Changelog: [v1.22.1...v1.23.0](https://github.com/knocklabs/knock-python/compare/v1.22.1...v1.23.0)

### Features

* **api:** api update ([b1d76bc](https://github.com/knocklabs/knock-python/commit/b1d76bc463172822bc2fad95586991c132431aa5))
* **api:** api update ([27e9425](https://github.com/knocklabs/knock-python/commit/27e94255f35365a57c78254789185c3e3fa059dd))
* **api:** api update ([9580e88](https://github.com/knocklabs/knock-python/commit/9580e88cd8e4447bee23afa25485e038d61a557d))
* **api:** api update ([453061c](https://github.com/knocklabs/knock-python/commit/453061c6e2671a8d57430dcc06054510ac513db5))


### Chores

* **ci:** skip uploading artifacts on stainless-internal branches ([3a0d565](https://github.com/knocklabs/knock-python/commit/3a0d56535fee93f9adf76615208dc37be7cc2acd))

## 1.22.1 (2026-03-05)

Full Changelog: [v1.22.0...v1.22.1](https://github.com/knocklabs/knock-python/compare/v1.22.0...v1.22.1)

### Chores

* **test:** do not count install time for mock server timeout ([fb90aa9](https://github.com/knocklabs/knock-python/commit/fb90aa9aeb75f917647c343385ab79e0e42aa85d))


### Refactors

* **types:** use `extra_items` from PEP 728 ([10ec48a](https://github.com/knocklabs/knock-python/commit/10ec48a716604bb5419a818320326e85c1eae04f))

## 1.22.0 (2026-03-02)

Full Changelog: [v1.21.0...v1.22.0](https://github.com/knocklabs/knock-python/compare/v1.21.0...v1.22.0)

### Features

* **api:** api update ([f5ea44f](https://github.com/knocklabs/knock-python/commit/f5ea44f29f3970dd2e6d5702d7811836afaabe3b))

## 1.21.0 (2026-03-02)

Full Changelog: [v1.20.2...v1.21.0](https://github.com/knocklabs/knock-python/compare/v1.20.2...v1.21.0)

### Features

* **api:** api update ([0136eea](https://github.com/knocklabs/knock-python/commit/0136eea9f2ef24caa2a1bdd07a48047a13f627e2))

## 1.20.2 (2026-02-27)

Full Changelog: [v1.20.1...v1.20.2](https://github.com/knocklabs/knock-python/compare/v1.20.1...v1.20.2)

### Chores

* **docs:** add missing descriptions ([02bea2b](https://github.com/knocklabs/knock-python/commit/02bea2b275c9680072ed89fb06634e957f017292))

## 1.20.1 (2026-02-24)

Full Changelog: [v1.20.0...v1.20.1](https://github.com/knocklabs/knock-python/compare/v1.20.0...v1.20.1)

### Chores

* **internal:** make `test_proxy_environment_variables` more resilient to env ([8a10ea7](https://github.com/knocklabs/knock-python/commit/8a10ea7436198b9016d7b9a7e2172372894baeaf))

## 1.20.0 (2026-02-23)

Full Changelog: [v1.19.0...v1.20.0](https://github.com/knocklabs/knock-python/compare/v1.19.0...v1.20.0)

### Features

* **api:** api update ([05255a7](https://github.com/knocklabs/knock-python/commit/05255a72441648cd184eb325fc66e24c18603cb7))
* **api:** api update ([dea9649](https://github.com/knocklabs/knock-python/commit/dea9649ac66c95288d2033d6e963827638c21572))
* **api:** api update ([a339941](https://github.com/knocklabs/knock-python/commit/a339941af5f8ead6905ef2a6bb1481f3345b3e91))
* **api:** api update ([56da8e9](https://github.com/knocklabs/knock-python/commit/56da8e943787fc0749e39e7cb6018e0c2ace35b3))
* **api:** api update ([44d9cb3](https://github.com/knocklabs/knock-python/commit/44d9cb30c7a1d8262d8ffa97d253634a4bbedafd))
* **api:** api update ([7549fe1](https://github.com/knocklabs/knock-python/commit/7549fe137fc6ed74676af248f979e0760c0948b1))
* **api:** api update ([5d9adba](https://github.com/knocklabs/knock-python/commit/5d9adbadcccf8a27d153a34d2190593757a05512))
* **api:** api update ([9f83db0](https://github.com/knocklabs/knock-python/commit/9f83db099daf463a4472fd154f3bad7ea697b1ad))
* **api:** api update ([a27fbba](https://github.com/knocklabs/knock-python/commit/a27fbbadfa3928f36d6fa7c0b824bc9bfd9dbde0))
* **api:** api update ([119c586](https://github.com/knocklabs/knock-python/commit/119c5866c95ab580fa3650d83fba133a6d51aa1f))
* **api:** api update ([8906815](https://github.com/knocklabs/knock-python/commit/89068157d348f7579adcd21e2514781a784f7bef))
* **api:** api update ([53f67f5](https://github.com/knocklabs/knock-python/commit/53f67f56d7aef82576bb80c1e26ad44c2f1a1d85))
* **api:** api update ([de9af64](https://github.com/knocklabs/knock-python/commit/de9af6473687644be3598673a1aedd37d170b329))
* **api:** api update ([8c88c54](https://github.com/knocklabs/knock-python/commit/8c88c545b234b0bbf876106d889c6f3ce41ef32d))
* **api:** api update ([6fa8331](https://github.com/knocklabs/knock-python/commit/6fa83315060530d14ad296f4d725e1e544d43faf))
* **api:** api update ([3ef2d85](https://github.com/knocklabs/knock-python/commit/3ef2d85dcb10221fb441a7c3869d19391e0504b6))
* **api:** api update ([c50a8ee](https://github.com/knocklabs/knock-python/commit/c50a8eeadf1e424505f2c112d74f66cadaa1d2cf))
* **api:** api update ([f4573c3](https://github.com/knocklabs/knock-python/commit/f4573c32948495b568f1201a5fb7404df4aadf51))
* **api:** api update ([94f9a57](https://github.com/knocklabs/knock-python/commit/94f9a57672939b32bb54f5586d778e25add94904))
* **api:** api update ([b85a638](https://github.com/knocklabs/knock-python/commit/b85a63858e283b9b898abd766a40eda69cc96889))
* **api:** api update ([7f5b0fc](https://github.com/knocklabs/knock-python/commit/7f5b0fc648526fe857fc615a3f583ce9b4c76697))
* **api:** api update ([79859d6](https://github.com/knocklabs/knock-python/commit/79859d6ca10acd18814ba447bf59d8289f361e74))
* **api:** api update ([66931f9](https://github.com/knocklabs/knock-python/commit/66931f970f1e98fb2152194ba9834e914538d109))
* **api:** api update ([c8a206a](https://github.com/knocklabs/knock-python/commit/c8a206a627961a6ece03ff8d9aeb371d73e5be04))
* **api:** api update ([47806ce](https://github.com/knocklabs/knock-python/commit/47806ce73d09bedb21d6ded55c68a5401d50abbe))
* **client:** add custom JSON encoder for extended type support ([0472a35](https://github.com/knocklabs/knock-python/commit/0472a35893d9d01adb3fcf1d272ebf57ee9e0fef))
* **client:** add support for binary request streaming ([a0ff5ec](https://github.com/knocklabs/knock-python/commit/a0ff5ec2d3132a0289449df2d5d2995488f79d42))


### Bug Fixes

* ensure streams are always closed ([007d337](https://github.com/knocklabs/knock-python/commit/007d337f07c9de1883d0580209aa743384e24925))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([ab076a9](https://github.com/knocklabs/knock-python/commit/ab076a9225fe2b2d013603b7136c7a76ea0f3300))
* use async_to_httpx_files in patch method ([47196d1](https://github.com/knocklabs/knock-python/commit/47196d100147ab585fdb4fb3e7e05b92b953c2ec))


### Chores

* add missing docstrings ([dad2da6](https://github.com/knocklabs/knock-python/commit/dad2da6573ee829b4ac6c44d480e7becd19a25e0))
* **ci:** upgrade `actions/github-script` ([751818a](https://github.com/knocklabs/knock-python/commit/751818aeedc73b4a53e9ddeb9966ff5973cdb3cf))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([227e51f](https://github.com/knocklabs/knock-python/commit/227e51fa9f367e8aa67f9fe9ce96c844c3925b9e))
* **docs:** use environment variables for authentication in code snippets ([89f2835](https://github.com/knocklabs/knock-python/commit/89f283596c21f14a316593dd8542c0ae8b872afc))
* format all `api.md` files ([867dcfb](https://github.com/knocklabs/knock-python/commit/867dcfbfb2039d433fd8e434fd59d82e410bcc0e))
* **internal:** add `--fix` argument to lint script ([be20a97](https://github.com/knocklabs/knock-python/commit/be20a97526ee33e626576d27f817f186218facb4))
* **internal:** add missing files argument to base client ([8737e4a](https://github.com/knocklabs/knock-python/commit/8737e4a0cd84c85d0887b2e0ce5d9acd034abe87))
* **internal:** add request options to SSE classes ([29a214d](https://github.com/knocklabs/knock-python/commit/29a214debc763dbe2a33648a831c2d85e219a6e2))
* **internal:** bump dependencies ([82c06e8](https://github.com/knocklabs/knock-python/commit/82c06e8ac65112bcede6c98dfc5c1d645a03e458))
* **internal:** codegen related update ([fb3e366](https://github.com/knocklabs/knock-python/commit/fb3e366f5c969b8c9956faeccab88f0882d6a263))
* **internal:** codegen related update ([98724ee](https://github.com/knocklabs/knock-python/commit/98724ee95eeaf2dffd5e725b212d223b9db1096a))
* **internal:** fix lint error on Python 3.14 ([82900b2](https://github.com/knocklabs/knock-python/commit/82900b2dd806553ad778e04ad77de0dc0cf276ac))
* **internal:** make `test_proxy_environment_variables` more resilient ([07b652c](https://github.com/knocklabs/knock-python/commit/07b652c4cc1dbd96fa814070d12a284ab22473dd))
* **internal:** update `actions/checkout` version ([ef96980](https://github.com/knocklabs/knock-python/commit/ef96980eff0e3a1d600df5e777cfdeabb486ce32))
* speedup initial import ([f5c9aa6](https://github.com/knocklabs/knock-python/commit/f5c9aa6dd753849ac29c12ca41e1723ac77d1892))
* update lockfile ([48e85d7](https://github.com/knocklabs/knock-python/commit/48e85d7d0cdd44f342abd95e1517dc4f51f1d67d))
* update mock server docs ([97e6a8a](https://github.com/knocklabs/knock-python/commit/97e6a8aab842615b61cb9c433626b4fba02734fc))

## 1.19.0 (2025-11-20)

Full Changelog: [v1.18.1...v1.19.0](https://github.com/knocklabs/knock-python/compare/v1.18.1...v1.19.0)

### Features

* **api:** Add bulk delete subscriptions ([19e98c2](https://github.com/knocklabs/knock-python/commit/19e98c23c849f558c931993cf4b4b51c8aa6cba9))
* **api:** api update ([fd69af2](https://github.com/knocklabs/knock-python/commit/fd69af2d0bceb8268ffe5332d27f164ba8d9cc40))
* **api:** api update ([73a3ba3](https://github.com/knocklabs/knock-python/commit/73a3ba3c1d5e370f31d781f13b211c18c0ba2b25))


### Bug Fixes

* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([8800c2d](https://github.com/knocklabs/knock-python/commit/8800c2da8a3bd29950d784f87c60d9725a5657b6))

## 1.18.1 (2025-11-10)

Full Changelog: [v1.18.0...v1.18.1](https://github.com/knocklabs/knock-python/compare/v1.18.0...v1.18.1)

### Bug Fixes

* compat with Python 3.14 ([372ebe8](https://github.com/knocklabs/knock-python/commit/372ebe855b40704df70a619d9db7855702c4e0fd))


### Chores

* **package:** drop Python 3.8 support ([57e0a18](https://github.com/knocklabs/knock-python/commit/57e0a18cc17b86273535c917669dc48fc322a3e3))

## 1.18.0 (2025-11-07)

Full Changelog: [v1.17.0...v1.18.0](https://github.com/knocklabs/knock-python/compare/v1.17.0...v1.18.0)

### Features

* **api:** api update ([be33019](https://github.com/knocklabs/knock-python/commit/be33019381cfb5ee35be3960c8ea28a7078b234a))
* **api:** support specifying a branch ([cbed5ed](https://github.com/knocklabs/knock-python/commit/cbed5ed3d3a8995d6167008addadec5e138e63e5))
* correct channel data schemas ([fadc24d](https://github.com/knocklabs/knock-python/commit/fadc24d9363b9cf33377e696cd6863dff8e38e55))


### Chores

* **internal:** grammar fix (it's -&gt; its) ([49b5e48](https://github.com/knocklabs/knock-python/commit/49b5e48c10abe112361fd92f4c7a74fc7543706a))

## 1.17.0 (2025-10-30)

Full Changelog: [v1.16.0...v1.17.0](https://github.com/knocklabs/knock-python/compare/v1.16.0...v1.17.0)

### Features

* **api:** api update ([7c98b41](https://github.com/knocklabs/knock-python/commit/7c98b41d8a73fb28f15094760ce8e8981017616f))
* **api:** api update ([da9738c](https://github.com/knocklabs/knock-python/commit/da9738cdc04fb7d602636f64be5fe089b9992660))
* **api:** api update ([ed246b8](https://github.com/knocklabs/knock-python/commit/ed246b8f6739ca8b2fde96173cb372d7b519c250))
* **api:** api update ([68227fd](https://github.com/knocklabs/knock-python/commit/68227fd65152d45667c893f552d14723c62ae0c2))
* **api:** api update ([f2d1c34](https://github.com/knocklabs/knock-python/commit/f2d1c34ea755e2a1f9e0320c6bd8ff2acf4d6fff))


### Bug Fixes

* **client:** close streams without requiring full consumption ([34ef2a9](https://github.com/knocklabs/knock-python/commit/34ef2a90d3a7d6f107f0e7bf0359e50b01623554))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([8126c82](https://github.com/knocklabs/knock-python/commit/8126c829c0d8ca30f80498c475bdae2c74990a59))

## 1.16.0 (2025-10-24)

Full Changelog: [v1.15.0...v1.16.0](https://github.com/knocklabs/knock-python/compare/v1.15.0...v1.16.0)

### Features

* **api:** api update ([882f43e](https://github.com/knocklabs/knock-python/commit/882f43e04f2ece4192d4129cb8b645eb00c368eb))
* **api:** api update ([9e7ddd1](https://github.com/knocklabs/knock-python/commit/9e7ddd1e98cc6bbd0578f43cd03d35ba27cd43a5))
* **api:** api update ([aca8efd](https://github.com/knocklabs/knock-python/commit/aca8efd87ecc7498810f6f362eb752b75f8b8b83))
* **api:** api update ([d227b37](https://github.com/knocklabs/knock-python/commit/d227b3706bfaf624e7976fd246f53b6d1d2cdc79))
* **api:** api update ([34169d3](https://github.com/knocklabs/knock-python/commit/34169d37993571958b4764b11d77dd87be129964))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([1f77d9e](https://github.com/knocklabs/knock-python/commit/1f77d9eaacb09cf4b1ff3ec7792a06484351af45))

## 1.15.0 (2025-10-13)

Full Changelog: [v1.14.0...v1.15.0](https://github.com/knocklabs/knock-python/compare/v1.14.0...v1.15.0)

### Features

* **api:** api update ([f20d9d2](https://github.com/knocklabs/knock-python/commit/f20d9d2b2a07ca1193140f4409d3701fe7bd00df))


### Chores

* **internal:** detect missing future annotations with ruff ([1ca76cb](https://github.com/knocklabs/knock-python/commit/1ca76cb3ed72befb82a5474996c2f4d4c928b205))

## 1.14.0 (2025-10-07)

Full Changelog: [v1.13.0...v1.14.0](https://github.com/knocklabs/knock-python/compare/v1.13.0...v1.14.0)

### Features

* **api:** api update ([fe14edf](https://github.com/knocklabs/knock-python/commit/fe14edf7b69eebbfea722f31c0a0d7ac028d4517))
* **api:** api update ([d9cfdc9](https://github.com/knocklabs/knock-python/commit/d9cfdc93c4b1a982872da71df168e135bc521693))
* **api:** api update ([70ea482](https://github.com/knocklabs/knock-python/commit/70ea482aac100dca502cd0e4d20e08c5ad17026b))
* **api:** manual updates ([1d338af](https://github.com/knocklabs/knock-python/commit/1d338af6eecf41a07c4aa178ce0363cdf17a5b0a))

## 1.13.0 (2025-09-24)

Full Changelog: [v1.12.1...v1.13.0](https://github.com/knocklabs/knock-python/compare/v1.12.1...v1.13.0)

### Features

* **api:** api update ([d7b6c47](https://github.com/knocklabs/knock-python/commit/d7b6c474cb8edcc4cfe34d9cd4e98523365a716b))
* **api:** api update ([35e2b49](https://github.com/knocklabs/knock-python/commit/35e2b4952d2a49e991c44c8051fd2a882a98ff9a))
* **api:** api update ([1cdaf26](https://github.com/knocklabs/knock-python/commit/1cdaf26e8af57ab84654b48b30fd54afc5c721ac))
* **api:** api update ([78563fd](https://github.com/knocklabs/knock-python/commit/78563fd72a7c20144d49770a2fb1d444cfa96d83))
* **api:** api update ([c2a6ebb](https://github.com/knocklabs/knock-python/commit/c2a6ebbc4de4158cabbc9a22f60c2cee346c3531))
* **api:** api update ([122f574](https://github.com/knocklabs/knock-python/commit/122f574b1018dededf82d02d01f56d055115ce40))
* **api:** api update ([b6b52d7](https://github.com/knocklabs/knock-python/commit/b6b52d7259d8c48f92f208d99756eb7fd234b0c4))
* **api:** api update ([da8cdc0](https://github.com/knocklabs/knock-python/commit/da8cdc052fe12a158e2f3e8081182fa0cada65f0))
* **api:** api update ([df20d51](https://github.com/knocklabs/knock-python/commit/df20d5158a8a0df0600147be6497c56feed1a257))
* **api:** api update ([b9007c9](https://github.com/knocklabs/knock-python/commit/b9007c9da8d172eeb43c0acb509ec12c7c3d0d9a))
* **api:** set idempotency key header by default ([9d22a7c](https://github.com/knocklabs/knock-python/commit/9d22a7ccd5ca33775cd60d1d2c6cc1b883d906ae))
* improve future compat with pydantic v3 ([125d0c3](https://github.com/knocklabs/knock-python/commit/125d0c3e2d2cbfaaee8b8c2460b9328fa7f1a47a))
* **types:** replace List[str] with SequenceNotStr in params ([e19113c](https://github.com/knocklabs/knock-python/commit/e19113cded8eccae475f30b36ae5585427bffe57))


### Bug Fixes

* avoid newer type syntax ([66ba143](https://github.com/knocklabs/knock-python/commit/66ba143f5c6e28cb7e04c0682f1da3dbe0a82f55))
* **compat:** compat with `pydantic&lt;2.8.0` when using additional fields ([c6ad6a9](https://github.com/knocklabs/knock-python/commit/c6ad6a98989bcb6b4ec6982ba7dc1303c5b832ec))


### Chores

* do not install brew dependencies in ./scripts/bootstrap by default ([4c552a6](https://github.com/knocklabs/knock-python/commit/4c552a66eaaa4a0d51a1d78819c3c9623e4a31b3))
* improve example values ([48505ea](https://github.com/knocklabs/knock-python/commit/48505eadad03840bdfe6b073fb4f059e3d05a9e8))
* **internal:** add Sequence related utils ([2032a76](https://github.com/knocklabs/knock-python/commit/2032a76fac21550c5198347c3f5a392e86616ca4))
* **internal:** change ci workflow machines ([a1760f4](https://github.com/knocklabs/knock-python/commit/a1760f41b2ca681bf983ae3b24c49516156fa7bd))
* **internal:** move mypy configurations to `pyproject.toml` file ([c9193ff](https://github.com/knocklabs/knock-python/commit/c9193ff2a63d7b83981dea86f0b7cfa11542c4cd))
* **internal:** update pydantic dependency ([0636d0b](https://github.com/knocklabs/knock-python/commit/0636d0bbc0f0b4e9559de931f93dc8e6217ad963))
* **internal:** update pyright exclude list ([40513b5](https://github.com/knocklabs/knock-python/commit/40513b513e482356c3abf8c4427e133da91f8a85))
* **tests:** simplify `get_platform` test ([e6d99e5](https://github.com/knocklabs/knock-python/commit/e6d99e582689202e25a841d02d225d72c9d5ca0b))
* **types:** change optional parameter type from NotGiven to Omit ([4a81616](https://github.com/knocklabs/knock-python/commit/4a81616dd316193b7e078076bde0ca530fade27d))

## 1.12.1 (2025-08-21)

Full Changelog: [v1.12.0...v1.12.1](https://github.com/knocklabs/knock-python/compare/v1.12.0...v1.12.1)

### Chores

* update github action ([4892cb7](https://github.com/knocklabs/knock-python/commit/4892cb7b29fe513f2c7a74cf220cdab0d5c150e5))

## 1.12.0 (2025-08-15)

Full Changelog: [v1.11.0...v1.12.0](https://github.com/knocklabs/knock-python/compare/v1.11.0...v1.12.0)

### Features

* **api:** api update ([f70a0b6](https://github.com/knocklabs/knock-python/commit/f70a0b69abdc524615482436e5b37d8b1322b604))


### Chores

* **internal:** codegen related update ([9ed4c52](https://github.com/knocklabs/knock-python/commit/9ed4c5232de6966be6fb11bc7b8177a8f0e439d2))
* **internal:** fix ruff target version ([be7a302](https://github.com/knocklabs/knock-python/commit/be7a30216cd43a35f08586000ec9ac04ac1aa8e9))
* **internal:** update comment in script ([e7b7278](https://github.com/knocklabs/knock-python/commit/e7b7278927e9d83e7860e2e94f3427f08626d5b1))
* update @stainless-api/prism-cli to v5.15.0 ([a6f9e47](https://github.com/knocklabs/knock-python/commit/a6f9e4701fde8bb018d4a120fa28da17de54e117))

## 1.11.0 (2025-08-05)

Full Changelog: [v1.10.1...v1.11.0](https://github.com/knocklabs/knock-python/compare/v1.10.1...v1.11.0)

### Features

* **client:** support file upload requests ([19135e5](https://github.com/knocklabs/knock-python/commit/19135e542bd4d6a02ee58a6ed9aa4517ec240af4))


### Bug Fixes

* **parsing:** parse extra field types ([4f39573](https://github.com/knocklabs/knock-python/commit/4f39573da7cf9751493d45420aa3c1fd6855b96a))


### Chores

* **project:** add settings file for vscode ([4c4c3b6](https://github.com/knocklabs/knock-python/commit/4c4c3b687846aa7898359fb2db897dc1639c2066))

## 1.10.1 (2025-07-22)

Full Changelog: [v1.10.0...v1.10.1](https://github.com/knocklabs/knock-python/compare/v1.10.0...v1.10.1)

### Bug Fixes

* **parsing:** ignore empty metadata ([a005f4a](https://github.com/knocklabs/knock-python/commit/a005f4a5439d93015041b87caecd9246ddc120f2))

## 1.10.0 (2025-07-15)

Full Changelog: [v1.9.0...v1.10.0](https://github.com/knocklabs/knock-python/compare/v1.9.0...v1.10.0)

### Features

* **api:** api update ([7673085](https://github.com/knocklabs/knock-python/commit/7673085795939d4ce7e23cf0f2926fa8c6a08978))
* **api:** api update ([b9f028b](https://github.com/knocklabs/knock-python/commit/b9f028b69089460aa522b023a272182803b6143c))
* clean up environment call outs ([fb2f0d5](https://github.com/knocklabs/knock-python/commit/fb2f0d522f82069c40d931fe26722fc52be70967))


### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([64799d2](https://github.com/knocklabs/knock-python/commit/64799d2f0f8288c23e86ed7df45eeb211866ac0b))
* **parsing:** correctly handle nested discriminated unions ([e8e1932](https://github.com/knocklabs/knock-python/commit/e8e1932417093bf612a0705cc7fada4a980f3a39))


### Chores

* **ci:** change upload type ([e71a7c5](https://github.com/knocklabs/knock-python/commit/e71a7c512b98a9910e1596462504105cf3e9d58d))
* **internal:** bump pinned h11 dep ([f2b5336](https://github.com/knocklabs/knock-python/commit/f2b53364b5dd9cfcc15bea2204dc42bc6e49d0f6))
* **package:** mark python 3.13 as supported ([ee5b244](https://github.com/knocklabs/knock-python/commit/ee5b244a23c584a6ccd61e85c56bb9e3e85dcb8d))
* **readme:** fix version rendering on pypi ([a2fae26](https://github.com/knocklabs/knock-python/commit/a2fae26e5dfa3c003f3f1cf2b45bf55fe47db724))

## 1.9.0 (2025-06-30)

Full Changelog: [v1.8.1...v1.9.0](https://github.com/knocklabs/knock-python/compare/v1.8.1...v1.9.0)

### Features

* **api:** api update ([c8ba197](https://github.com/knocklabs/knock-python/commit/c8ba197008e7f90ff4005223037e260c55e8df67))
* **api:** api update ([5379162](https://github.com/knocklabs/knock-python/commit/5379162632b4d170aa98b5f05cfb182823e3916e))


### Bug Fixes

* **ci:** correct conditional ([4fca14e](https://github.com/knocklabs/knock-python/commit/4fca14eea5991a391667ee0b7eeb4262bb1a1306))
* **ci:** release-doctor — report correct token name ([2fc22a4](https://github.com/knocklabs/knock-python/commit/2fc22a4fc600700721d43872047fca2c0c8ff999))


### Chores

* **ci:** only run for pushes and fork pull requests ([4c11d9d](https://github.com/knocklabs/knock-python/commit/4c11d9d7191034b78abbd43f93b2a2062bbbdb79))

## 1.8.1 (2025-06-24)

Full Changelog: [v1.8.0...v1.8.1](https://github.com/knocklabs/knock-python/compare/v1.8.0...v1.8.1)

### Chores

* **tests:** skip some failing tests on the latest python versions ([e4d646c](https://github.com/knocklabs/knock-python/commit/e4d646c9b1981e15ced10294cd7cc6bfea1a8117))

## 1.8.0 (2025-06-21)

Full Changelog: [v1.7.1...v1.8.0](https://github.com/knocklabs/knock-python/compare/v1.7.1...v1.8.0)

### Features

* **api:** api update ([4f1b799](https://github.com/knocklabs/knock-python/commit/4f1b799dcdf50253c531f5c1c9b71c6feec3cd98))
* **client:** add support for aiohttp ([43bd2be](https://github.com/knocklabs/knock-python/commit/43bd2beae3e2e969ab3af11b3a40b0e3ce58a9c1))


### Bug Fixes

* **tests:** fix: tests which call HTTP endpoints directly with the example parameters ([beb242d](https://github.com/knocklabs/knock-python/commit/beb242d5a2280d777875f6b2481f2647ae9656b1))


### Chores

* **ci:** enable for pull requests ([38cb0ce](https://github.com/knocklabs/knock-python/commit/38cb0ce8e86ff6fe1c676805bfb708ab37ed4319))
* **internal:** update conftest.py ([5bcbc15](https://github.com/knocklabs/knock-python/commit/5bcbc15a618a92a5b4bbf73c612583566d78989d))
* **readme:** update badges ([b72984d](https://github.com/knocklabs/knock-python/commit/b72984d6cf99fbb5d78e5af92e6ef82cae007a31))
* **tests:** add tests for httpx client instantiation & proxies ([e971449](https://github.com/knocklabs/knock-python/commit/e9714490d78f9f477437425a72451c1a5a74b16c))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([7239e56](https://github.com/knocklabs/knock-python/commit/7239e56653b2b96dda92053ef69c1e944e9e8980))

## 1.7.1 (2025-06-13)

Full Changelog: [v1.7.0...v1.7.1](https://github.com/knocklabs/knock-python/compare/v1.7.0...v1.7.1)

### Bug Fixes

* **client:** correctly parse binary response | stream ([86075af](https://github.com/knocklabs/knock-python/commit/86075af572ff7b0548a48f0fb741f8a3a3eca30a))


### Chores

* **tests:** run tests in parallel ([c6d9045](https://github.com/knocklabs/knock-python/commit/c6d90450c3c7923b81e2ddb74a249577b1571e8f))

## 1.7.0 (2025-06-12)

Full Changelog: [v1.6.0...v1.7.0](https://github.com/knocklabs/knock-python/compare/v1.6.0...v1.7.0)

### Features

* **api:** api update ([af68902](https://github.com/knocklabs/knock-python/commit/af689026b590d09e01399be27cfa17176cad9298))
* **api:** api update ([07d105a](https://github.com/knocklabs/knock-python/commit/07d105ab760200c6500670c92c29ca03c187f5d7))

## 1.6.0 (2025-06-06)

Full Changelog: [v1.5.0...v1.6.0](https://github.com/knocklabs/knock-python/compare/v1.5.0...v1.6.0)

### Features

* **api:** api update ([24475ca](https://github.com/knocklabs/knock-python/commit/24475ca823f2ba3ba4633898e65c92265225d4d8))

## 1.5.0 (2025-06-04)

Full Changelog: [v1.4.0...v1.5.0](https://github.com/knocklabs/knock-python/compare/v1.4.0...v1.5.0)

### Features

* **api:** api update ([d1373fc](https://github.com/knocklabs/knock-python/commit/d1373fca14df49d70f39a976cfc06655d47e63f4))
* **client:** add follow_redirects request option ([89019e2](https://github.com/knocklabs/knock-python/commit/89019e20bc3f965a662dfa8abc33b4608b5b2e12))


### Chores

* **docs:** remove reference to rye shell ([7a8cea9](https://github.com/knocklabs/knock-python/commit/7a8cea9054c4c620a621d79eb15ba0159deadd39))
* **docs:** remove unnecessary param examples ([bd97370](https://github.com/knocklabs/knock-python/commit/bd973709e9044293a48639c3a9fb403f7448f697))

## 1.4.0 (2025-05-29)

Full Changelog: [v1.3.0...v1.4.0](https://github.com/knocklabs/knock-python/compare/v1.3.0...v1.4.0)

### Features

* **api:** api update ([5a60edb](https://github.com/knocklabs/knock-python/commit/5a60edb537de411fb6384b6d77ad3a2cfa91dbc1))

## 1.3.0 (2025-05-27)

Full Changelog: [v1.2.0...v1.3.0](https://github.com/knocklabs/knock-python/compare/v1.2.0...v1.3.0)

### Features

* **api:** api update ([3a85980](https://github.com/knocklabs/knock-python/commit/3a85980ee3c9fbf228d458e7870c43b004fba4db))
* **api:** api update ([db342a3](https://github.com/knocklabs/knock-python/commit/db342a373ce3ebc82665b3213710e4d041b41ae8))


### Chores

* **docs:** grammar improvements ([7c7a2a6](https://github.com/knocklabs/knock-python/commit/7c7a2a62bdebf97bd230a7ac6d570de5f991d5cc))

## 1.2.0 (2025-05-20)

Full Changelog: [v1.1.0...v1.2.0](https://github.com/knocklabs/knock-python/compare/v1.1.0...v1.2.0)

### Features

* **api:** api update ([8a7cda4](https://github.com/knocklabs/knock-python/commit/8a7cda4e53e03c5aabe8c77c622e474e7c7f8200))

## 1.1.0 (2025-05-16)

Full Changelog: [v1.0.0...v1.1.0](https://github.com/knocklabs/knock-python/compare/v1.0.0...v1.1.0)

### Features

* **api:** api update ([e88471a](https://github.com/knocklabs/knock-python/commit/e88471a8b9c90f68d9ff6438298754f8b63148cc))
* **api:** api update ([07aa7ef](https://github.com/knocklabs/knock-python/commit/07aa7ef945058ad65a8b7586c74dabf156c69cfb))
* **api:** removes duplicate activities section ([5e79f8b](https://github.com/knocklabs/knock-python/commit/5e79f8b6dc84a299099052a204f50c8522671d51))


### Bug Fixes

* **package:** support direct resource imports ([03d835a](https://github.com/knocklabs/knock-python/commit/03d835a305fe7024814c863ed902481ec509b439))


### Chores

* **ci:** fix installation instructions ([aad60e0](https://github.com/knocklabs/knock-python/commit/aad60e07fd672462e4689125a20f4f62a99d18de))
* **ci:** upload sdks to package manager ([6793aeb](https://github.com/knocklabs/knock-python/commit/6793aeb32db67c2f41dc3c721c64b25471031c13))
* **internal:** avoid errors for isinstance checks on proxies ([49ba469](https://github.com/knocklabs/knock-python/commit/49ba46929f05e16a4d134ce201d7a10bbfd09b4b))
* **internal:** version bump ([797719a](https://github.com/knocklabs/knock-python/commit/797719ac713c52ac1abae12df3b3667ee3d536aa))

## 1.0.0 (2025-05-01)

Full Changelog: [v0.5.14...v1.0.0](https://github.com/knocklabs/knock-python/compare/v0.5.14...v1.0.0)

### Features

* **api:** change bearer to apiKey ([e60151b](https://github.com/knocklabs/knock-python/commit/e60151bd41f397e88efe05b3e840cb68e381d905))
* **api:** manual updates ([eb73590](https://github.com/knocklabs/knock-python/commit/eb7359063da79651f4b9b6e3cb3cc98193fdf3e3))
* **api:** manual updates ([1bfb46a](https://github.com/knocklabs/knock-python/commit/1bfb46a32e5096222aa287d7f89c1aca51e729c4))
* **api:** manual updates ([b6dfc31](https://github.com/knocklabs/knock-python/commit/b6dfc317eb100bf92f95eb09390a3e58f14f9617))
* update java publishing ([9787ace](https://github.com/knocklabs/knock-python/commit/9787acecdcb3751953cda4bcd4f7d2c5e1342c4b))


### Chores

* sync repo ([469e618](https://github.com/knocklabs/knock-python/commit/469e618bdf602fe17c7c8e3864a0f98d37290a13))
* update SDK settings ([2b8d91b](https://github.com/knocklabs/knock-python/commit/2b8d91b7061ba139c73cd0396403b11b81a0b3a8))
* update SDK settings ([6b3d2cb](https://github.com/knocklabs/knock-python/commit/6b3d2cb2918d0bef4b31b2d99379ffd040654087))
* update SDK settings ([5ee4eed](https://github.com/knocklabs/knock-python/commit/5ee4eedde1c156d4487d2e3b32244d9ca61604bc))
* update SDK settings ([93c9ab3](https://github.com/knocklabs/knock-python/commit/93c9ab3b2d8bd90acc8849f44ca98116631dc153))
* update SDK settings ([407b41a](https://github.com/knocklabs/knock-python/commit/407b41aa3c15d369eafa4e37e6b159a463960909))
* update SDK settings ([6607045](https://github.com/knocklabs/knock-python/commit/660704562513e68309b48e7cb2eb078d87c9a20a))
* update SDK settings ([383e9e7](https://github.com/knocklabs/knock-python/commit/383e9e7e6a2b69e1305e1f95d35b4a6656b0f479))
