<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_comprehend/apis/operations.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.classify_document2

- **Route**: `POST /#ClassifyDocument`
- **Auth**: `sigv4`
- **Signature**: `def classify_document2(x_amz_target: XAmzTargetClassifyDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ClassifyDocument2ErrorBody]`
- **Error**: `ClassifyDocument2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetClassifyDocumentOrStr` | `amazon_comprehend/models/enums/x_amz_target_classify_document.py` |
| `ClassifyDocument2ErrorBody` | `amazon_comprehend/errors/classify_document2_error.py` |

### client.operations.contains_pii_entities2

- **Route**: `POST /#ContainsPiiEntities`
- **Auth**: `sigv4`
- **Signature**: `def contains_pii_entities2(x_amz_target: XAmzTargetContainsPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ContainsPiiEntities2ErrorBody]`
- **Error**: `ContainsPiiEntities2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetContainsPiiEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_contains_pii_entities.py` |
| `ContainsPiiEntities2ErrorBody` | `amazon_comprehend/errors/contains_pii_entities2_error.py` |

### client.operations.detect_dominant_language2

- **Route**: `POST /#DetectDominantLanguage`
- **Auth**: `sigv4`
- **Signature**: `def detect_dominant_language2(x_amz_target: XAmzTargetDetectDominantLanguageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectDominantLanguage2ErrorBody]`
- **Error**: `DetectDominantLanguage2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectDominantLanguageOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_dominant_language.py` |
| `DetectDominantLanguage2ErrorBody` | `amazon_comprehend/errors/detect_dominant_language2_error.py` |

### client.operations.detect_entities2

- **Route**: `POST /#DetectEntities`
- **Auth**: `sigv4`
- **Signature**: `def detect_entities2(x_amz_target: XAmzTargetDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectEntities2ErrorBody]`
- **Error**: `DetectEntities2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_entities.py` |
| `DetectEntities2ErrorBody` | `amazon_comprehend/errors/detect_entities2_error.py` |

### client.operations.detect_key_phrases2

- **Route**: `POST /#DetectKeyPhrases`
- **Auth**: `sigv4`
- **Signature**: `def detect_key_phrases2(x_amz_target: XAmzTargetDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectKeyPhrases2ErrorBody]`
- **Error**: `DetectKeyPhrases2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectKeyPhrasesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_key_phrases.py` |
| `DetectKeyPhrases2ErrorBody` | `amazon_comprehend/errors/detect_key_phrases2_error.py` |

### client.operations.detect_pii_entities2

- **Route**: `POST /#DetectPiiEntities`
- **Auth**: `sigv4`
- **Signature**: `def detect_pii_entities2(x_amz_target: XAmzTargetDetectPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectPiiEntities2ErrorBody]`
- **Error**: `DetectPiiEntities2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectPiiEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_pii_entities.py` |
| `DetectPiiEntities2ErrorBody` | `amazon_comprehend/errors/detect_pii_entities2_error.py` |

### client.operations.detect_sentiment2

- **Route**: `POST /#DetectSentiment`
- **Auth**: `sigv4`
- **Signature**: `def detect_sentiment2(x_amz_target: XAmzTargetDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectSentiment2ErrorBody]`
- **Error**: `DetectSentiment2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_sentiment.py` |
| `DetectSentiment2ErrorBody` | `amazon_comprehend/errors/detect_sentiment2_error.py` |

### client.operations.detect_syntax2

- **Route**: `POST /#DetectSyntax`
- **Auth**: `sigv4`
- **Signature**: `def detect_syntax2(x_amz_target: XAmzTargetDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectSyntax2ErrorBody]`
- **Error**: `DetectSyntax2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectSyntaxOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_syntax.py` |
| `DetectSyntax2ErrorBody` | `amazon_comprehend/errors/detect_syntax2_error.py` |

### client.operations.detect_targeted_sentiment2

- **Route**: `POST /#DetectTargetedSentiment`
- **Auth**: `sigv4`
- **Signature**: `def detect_targeted_sentiment2(x_amz_target: XAmzTargetDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectTargetedSentiment2ErrorBody]`
- **Error**: `DetectTargetedSentiment2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectTargetedSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_targeted_sentiment.py` |
| `DetectTargetedSentiment2ErrorBody` | `amazon_comprehend/errors/detect_targeted_sentiment2_error.py` |

### client.operations.detect_toxic_content

- **Route**: `POST /#DetectToxicContent`
- **Auth**: `sigv4`
- **Signature**: `def detect_toxic_content(x_amz_target: XAmzTargetDetectToxicContentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectToxicContentErrorBody]`
- **Error**: `DetectToxicContentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectToxicContentOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_toxic_content.py` |
| `DetectToxicContentErrorBody` | `amazon_comprehend/errors/detect_toxic_content_error.py` |

