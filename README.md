<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/easyrev/easyrev@main/assets/header.jpg" alt="Misty blue dunes lit by a soft amber glow" width="100%">
</p>

Working on **AI data infrastructure** and **distributed multimodal data pipelines** — turning raw text, image, audio, and video corpora into reliable, high-throughput training datasets.

- **Distributed DataFlow & Deduplication** ([Data-Juicer](https://github.com/datajuicer/data-juicer/pulls?q=is%3Apr+is%3Amerged+author%3Aeasyrev), [Ray Data](https://github.com/ray-project/ray/pulls?q=is%3Apr+author%3Aeasyrev)) — streaming Arrow/JSON ingestion, zero-copy column projection and filtering on `RayDataset` ([#1482](https://github.com/datajuicer/data-juicer/pull/1482), [#1459](https://github.com/datajuicer/data-juicer/pull/1459)), bounded-memory SimHash and batched Ray/Redis exact deduplication ([#1457](https://github.com/datajuicer/data-juicer/pull/1457), [#1458](https://github.com/datajuicer/data-juicer/pull/1458)), and multimodal image/video dedup correctness ([#1485](https://github.com/datajuicer/data-juicer/pull/1485)).
- **Multimodal Storage & Dataset Versioning** ([Lance](https://github.com/lance-format/lance/pulls?q=is%3Apr+is%3Amerged+author%3Aeasyrev)) — bounded-memory streaming reads and encodes for wide columnar layouts ([#13583](https://github.com/lance-format/lance/pull/13583), [#12869](https://github.com/lance-format/lance/pull/12869), [#12525](https://github.com/lance-format/lance/pull/12525)), Blob v2 descriptor reads ([#13574](https://github.com/lance-format/lance/pull/13574)), session memory limits ([#12794](https://github.com/lance-format/lance/pull/12794)), and transactional commit/index conflict handling ([#11230](https://github.com/lance-format/lance/pull/11230), [#10341](https://github.com/lance-format/lance/pull/10341)).

<details>
<summary>Merged pull requests</summary>

<!-- merges:start -->
**lance-format/lance** (15)<br>
[#13583](https://github.com/lance-format/lance/pull/13583) perf(file): bound in-flight structural page encodes<br>
[#13582](https://github.com/lance-format/lance/pull/13582) perf(encoding): shard MiniBlock reads for fixed-size lists of primitives<br>
[#13575](https://github.com/lance-format/lance/pull/13575) test(encoding): enable Tokio timers in standalone package tests<br>
[#13574](https://github.com/lance-format/lance/pull/13574) fix(dataset): read existing Blob v2 columns as descriptors in add_columns<br>
[#12869](https://github.com/lance-format/lance/pull/12869) perf: reuse encoded narrow pages across budgeted read units<br>
[#12820](https://github.com/lance-format/lance/pull/12820) perf(encoding): enable incremental MiniBlock loading through struct layers<br>
[#12794](https://github.com/lance-format/lance/pull/12794) feat(python): expose Session read_memory_limit<br>
[#12525](https://github.com/lance-format/lance/pull/12525) perf(encoding): stream oversized dense mini-block pages on demand<br>
[#11770](https://github.com/lance-format/lance/pull/11770) perf(scan): probe unmeasured variable-width batches before readahead<br>
[#11769](https://github.com/lance-format/lance/pull/11769) perf(encoding): split oversized wide variable-width pages on write<br>
[#11540](https://github.com/lance-format/lance/pull/11540) perf(encoding): implement page bridging for variable full-zip pages<br>
[#11230](https://github.com/lance-format/lance/pull/11230) fix: reclaim index directories of commits verified as not landed<br>
[#10341](https://github.com/lance-format/lance/pull/10341) fix(index): conflict CreateIndex with a DataReplacement of a packed parent<br>
[#10293](https://github.com/lance-format/lance/pull/10293) fix(python): pass commit failures to lease context managers<br>
[#9617](https://github.com/lance-format/lance/pull/9617) feat(python): preserve re-scannable merge sources

**datajuicer/data-juicer** (7)<br>
[#1485](https://github.com/datajuicer/data-juicer/pull/1485) fix(dedup): preserve media sequence order and context handles in image and video deduplicators<br>
[#1484](https://github.com/datajuicer/data-juicer/pull/1484) fix(mapper): reuse decoded PIL images for image_bytes and align duplicate slots in vision mappers<br>
[#1482](https://github.com/datajuicer/data-juicer/pull/1482) perf(ray): project decision columns and filter Arrow batches zero-copy in RayDataset<br>
[#1481](https://github.com/datajuicer/data-juicer/pull/1481) perf(lerobot): stream FFmpeg frame encoding and write Arrow float32 Parquet<br>
[#1459](https://github.com/datajuicer/data-juicer/pull/1459) perf(ray): stream Arrow JSON batches in JSONStreamDatasource without full-file buffering<br>
[#1458](https://github.com/datajuicer/data-juicer/pull/1458) perf(dedup): batch Ray exact deduplicator actor and Redis lookups<br>
[#1457](https://github.com/datajuicer/data-juicer/pull/1457) perf(deduplicator): stream long-document SimHash shingles in bounded batches

**allenai/vla-evaluation-harness** (1)<br>
[#255](https://github.com/allenai/vla-evaluation-harness/pull/255) fix(robodojo): align batch failures and PhysX retries with Verified

**Eventual-Inc/Daft** (1)<br>
[#7573](https://github.com/Eventual-Inc/Daft/pull/7573) feat(sql): support CROSS JOIN syntax
<!-- merges:end -->

</details>
