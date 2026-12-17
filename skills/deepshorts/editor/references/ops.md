# The timeline's operations

Generated from the timeline engine by `make skill-reference` in the server: a test fails when this file is stale. Don't edit it by hand.

`doc_edit` and `doc_check` take `ops` as `{name, args}`. Times are in milliseconds. A refused operation answers `Edit N of M` with what is wrong. Arguments are listed for the operations agents send most (needed first; the rest in brackets); for the others read the print and `scripts.md`, which uses them.

| Operation | Does | Arguments |
|---|---|---|
| `canvas.update` | Change project settings | patch |
| `caption.addTrack` | Add captions |  |
| `caption.edit` | Edit captions |  |
| `caption.reflow` | Reflow captions |  |
| `caption.setGraphic` | Change caption style |  |
| `caption.setLayout` | Move captions |  |
| `caption.setSegmentGraphic` | Change a caption segment's style |  |
| `caption.syncSource` | Sync captions to source |  |
| `caption.toggleSegment` | Hide caption segment |  |
| `caption.update` | Edit caption words |  |
| `clip.rename` | Rename clip | clipId, name |
| `clip.replaceRef` | Replace media |  |
| `clip.setMask` | Change mask |  |
| `clip.setTransform` | Move or resize clip |  |
| `clip.update` | Change clip | clipId, patch |
| `code.applyLook` | Apply look |  |
| `code.detachWords` | Detach from captions |  |
| `code.linkWords` | Link graphic to words |  |
| `code.pinSegment` | Pin graphic to a caption segment |  |
| `code.resetOverride` | Reset graphic element |  |
| `code.setLinkOwn` | Use my own words |  |
| `code.setOverride` | Change graphic element |  |
| `code.setValues` | Change graphic inputs |  |
| `cut.pause` | Set a pause |  |
| `cut.restore` | Bring words back |  |
| `cut.strike` | Strike words |  |
| `doc.replace` | Restore project |  |
| `effect.add` | Add effect | itemId, type, [params], [id] |
| `item.add` | Add clip |  |
| `item.delete` | Delete clips | itemIds |
| `item.duplicate` | Duplicate clip |  |
| `item.move` | Move clip | itemId, [start], [trackId], [newTrack] |
| `item.setAnimation` | Change animation |  |
| `item.split` | Split clip | itemId, atMs, [newItemId] |
| `item.trim` | Trim clip | itemId, edge, atMs, [sourceDurationMs] |
| `item.update` | Change clip timing | itemId, patch, [sourceDurationMs] |
| `keyframe.delete` | Delete keyframe |  |
| `keyframe.move` | Move keyframe |  |
| `keyframe.setTiming` | Change keyframe timing |  |
| `keyframe.upsert` | Set keyframe | itemId, property, atMs, value |
| `pending.fail` | Mark clip as failed |  |
| `pending.fill` | Fill in clip |  |
| `pending.set` | Mark clip as in progress |  |
| `scene.add` | Add scene |  |
| `scene.delete` | Delete scene | id |
| `scene.make` | Move to new scene |  |
| `scene.merge` | Merge scenes |  |
| `scene.move` | Move scene |  |
| `scene.split` | Split scene |  |
| `scene.trim` | Trim scene |  |
| `shape.update` | Change shape |  |
| `track.add` | Add track |  |
| `track.delete` | Delete track |  |
| `track.rename` | Rename track | trackId, name |
| `track.reorder` | Reorder tracks |  |
| `track.setHidden` | Hide track | trackId, hidden |
| `track.setMagnetic` | Join clips |  |
| `track.setMuted` | Mute track | trackId, muted |
| `track.setVolume` | Set track volume | trackId, volume |
| `transition.remove` | Remove transition |  |
| `transition.set` | Add transition |  |
| `transition.setDuration` | Set transition length |  |
| `transition.update` | Change transition |  |
| `variable.add` | Add variable |  |
| `variable.bind` | Use variable |  |
| `variable.remove` | Remove variable |  |
| `variable.unbind` | Stop using variable |  |
| `variable.update` | Change variable |  |
