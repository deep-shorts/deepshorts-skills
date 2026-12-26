# A flavor's form

Part of the `writing-skills` skill. The form is what a person fills in to run the flavor: one or two
required inputs and a few optional ones. **Only a flavor has one.** A format it uses says in words what it
needs to start; the flavor's form asks for it, or its page fixes it, so every need of the format has an
answer in one of the two. `skill_save` takes it whole in `form`; `skill_get` with
`draft: true` answers it, to change and send back (left out, it stays). It's a flat JSON Schema
object, with `x-ds` for what JSON Schema has no word for:

```json
{
  "type": "object",
  "properties": {
    "story": { "type": "string", "title": "Story", "description": "A topic, your notes or a finished script", "maxLength": 6000, "x-ds": { "rows": 6, "placeholder": "How an EMI works" } },
    "length": { "type": "string", "title": "Length", "default": "30", "oneOf": [{ "const": "30", "title": "30 seconds" }, { "const": "60", "title": "1 minute" }] },
    "references": { "type": "array", "title": "Reference images", "items": { "type": "string" }, "maxItems": 6, "x-ds": { "media": "image" } },
    "voice": { "type": "string", "title": "Voice", "x-ds": { "library": "voice", "aiDecides": true } },
    "caption_style": { "type": "string", "title": "Caption style", "x-ds": { "library": "caption-style", "aiDecides": true } }
  },
  "required": ["story"]
}
```

| Input | Field |
|---|---|
| Words | `type: "string"`; `minLength`, `maxLength`; `x-ds.rows` for a tall box, `x-ds.placeholder` |
| A web address, a date | `format`: `uri`, `date`, `date-time` |
| A number | `type: "number"` or `"integer"`; `minimum`, `maximum` |
| Yes or no | `type: "boolean"` |
| One of a few | `type: "string"` with `oneOf: [{const, title}]` (words only) or `enum` |
| Several of a few | `type: "array"`, `items: {type: "string", anyOf: [{const, title}]}`, `minItems`, `maxItems` |
| A file | `type: "string"`, `x-ds.media`: `image`, `video`, `audio`, or a list of them |
| Several files | `type: "array"`, `items: {type: "string"}`, `maxItems`, `x-ds.media` |
| A Library item | `type: "string"`, `x-ds.library`: `caption-style`, `voice` or `motion-graphic` |
| A colour, a font | `type: "string"`, `x-ds.color: true`, `x-ds.font: true` |

- Every input has a `title` (its label); `description` is the hint under it.
- Names are `lower_case_words`, and the page tags them: `[@Story](ds://input/story)`.
- `x-ds.aiDecides: true`: left blank, the agent picks. Never on a required input.
- `x-ds.when: {field: "narrated", is: [true]}`: shown only for that answer. Never on a required input.
- Flat: no nested objects, no lists of objects, no `pattern`. What the app can't draw is refused, in
  plain words.
- A `default` for a Library input is one of its items, as a tag, or left out.
- Ask for as little as the flavor can't work without: what has a good default is a default on the page.
