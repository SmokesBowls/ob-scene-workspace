# DECISION-0002: Donor-Scene Method

Decision: Use a known-working donor scene as forensic evidence before defining the first `.osp` package, generalized Markdown scene schema, or Godot runtime adapter.

Date: 2026-07-21

Status: Accepted

## Context

Early Ob-Scene discussion exposed three tempting specification-first tasks:

- define `.osp`;
- define the Obsidian Markdown schema;
- build the Godot adapter.

None had yet been grounded in the complete requirements of a real playable scene. The Kenney Mini Arena project provides a small working Godot scene whose dependencies, hierarchy, transforms, resources, rendering state, collision policy, scripts, and autoloads can be inspected headlessly.

The donor project at `/mnt/data-drive/kenny` is an Obsidian vault containing the extracted contents of `/home/mytruelove/Downloads/Starter-Kit-Basic-Scene-main.zip`. It was mutable during controlled archaeology; the ZIP is the restoration boundary. That archaeology is now complete, so the extracted vault is frozen as a reference fixture.

## Alternatives considered

1. Design `.osp` from architectural intuition.
   - Rejected because it risks speculative fields, missing required engine facts, and premature generalization.

2. Start with a generalized Markdown schema.
   - Rejected because authored syntax should follow the proven package capability boundary rather than dictate it prematurely.

3. Import or absorb Godot project structure as Ob-Scene architecture.
   - Rejected because Godot is a runtime adapter and evidence source, not canonical Ob-Scene representation.

4. Inspect donor GLB assets only.
   - Superseded as the final forensic target after those assets were proven healthy. Individual assets do not contain assembly placement, camera, lighting, environment, or scene-level dependency facts.

5. Inspect the assembled donor scene and derive narrow acceptance facts.
   - Accepted.

## Reason

The assembled scene converts design assumptions into measurable evidence. The first package can be limited to facts the donor demonstrably requires, and reconstruction can be judged by deterministic counts and field values rather than visual similarity.

## Consequences

- The Kenney project is a specification fixture, not an Ob-Scene source repository.
- Its inspector was changed to improve evidence collection; further exploratory changes stop now that the fixture is frozen.
- Godot node/resource forms are observed adapter representations; they do not automatically become canonical `.osp` vocabulary.
- The first `.osp` is deliberately narrow.
- Dialogue, quests, generalized terrain, inventory, player profiles, and other domains are excluded unless the selected vertical slice proves they are required.
- The current acceptance baseline includes six asset instances, five unique asset sources, six mesh instances, one camera, one directional light, one environment, one generated floor primitive, zero attached scripts, and zero autoloads.
- The next artifact separates `observed_fact`, `required_contract_expression`, and `prospective_owner`.
- Portability is not proven until the equivalent scene launches through Ob-Scene outside the donor project structure.
