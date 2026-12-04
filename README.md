# Backend AI adoption that BuiltWith cannot see

A technology lookup tool like BuiltWith reads what a web page loads: the analytics tag, the chat widget, the CDN. That is the right tool for the frontend. A call from a company's servers to OpenAI or Anthropic leaves nothing in the page a browser receives, so no HTML scan can find it.

The place a company does name those vendors is its trust center: the subprocessor list, the legal page that lists every third party it sends customer data to. SpecStream reads those lists again on a schedule and records every vendor a company adds or removes, dated the day the change is first seen, with the page it was read on.

## The measurement

Between November 12 and December 2, 2026 the dataset recorded 4,988 additions and removals across 968 companies. From it we took every addition of an AI model vendor, fetched each company's homepage once and searched the raw HTML, inline scripts included, for the vendor's name or domain. Any mention counted as visible, marketing copy included, which is generous to the HTML side.

174 homepages answered with a full page, and between them they had added 232 AI vendors. **163 of the 232 additions, 70%, left no trace in the homepage HTML.** 120 of the 174 homepages named none of the AI vendors their company had added.

The full write up, with the table by vendor: [Why frontend HTML crawlers miss backend AI adoption](https://dev.to/specstream/why-frontend-html-crawlers-miss-backend-ai-adoption-4988-live-saas-vendor-changes-across-968-e6e).

## Reproduce it on the open sample

`invisible_ai_check.py` repeats the test on the open sample of the dataset (2,500 rows, CC BY 4.0, on Hugging Face and on Zenodo as [10.5281/zenodo.24810779](https://zenodo.org/records/24810779)). Python 3.9 or newer, standard library only. It reads one homepage a second.

```bash
git clone https://github.com/specstream/builtwith-alternative-trust-center-tech-churn
cd builtwith-alternative-trust-center-tech-churn
python invisible_ai_check.py --out result.csv
```

Output of the run on December 4, 2026:

```text
vendor         additions  in homepage HTML
Anthropic             46                17
OpenAI                29                10
OpenRouter            16                 1
ElevenLabs            16                 3
Fireworks AI           7                 0
AssemblyAI             7                 1
Deepgram               6                 0
Groq                   6                 3
Mistral AI             2                 0
135 AI vendor additions at 100 companies; 100 (74%) not visible in homepage HTML
```

Homepages change, so a later run moves by a few points. The picture holds: most AI adoption shows only on the subprocessor page.

## What it means for whoever sells on stack data

If you sell to companies that just adopted a model vendor (an eval tool, an AI security product, a GPU cloud, a cost tracker), a frontend scan finds at most three in ten of them, mostly the ones that put a model name in their marketing. The rest are on the subprocessor page, because that page is where a company gives its customers notice of a new vendor.

For frontend tags BuiltWith is the reference. For backend vendors:

* The full churn list, every addition and removal with its source page: [specstream.ai/data/tech-churn](https://specstream.ai/data/tech-churn)
* Companies that add or drop one vendor, by name, free to search: [specstream.ai/tools/saas-tech-churn-tracker](https://specstream.ai/tools/saas-tech-churn-tracker)
* The two approaches side by side, with prices: [specstream.ai/alternatives/builtwith](https://specstream.ai/alternatives/builtwith)
* One company's subprocessors by API, as DORA Register of Information rows with GLEIF LEIs, $0.05 a lookup: `GET https://api.specstream.ai/v1/data/dora/subprocessors?domain=stripe.com&format=json`
* The trust center graph as an open dataset, AI subprocessors across 6,692 trust centers (CC BY 4.0): [Zenodo 10.5281/zenodo.24809746](https://zenodo.org/records/24809746)

## Plans

New accounts get $2 of credit with no card. Monthly plans turn their full fee into credit: Starter $49, Growth $199, Scale $499, Enterprise from $2,500 a month. Ready lists start at $15. [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT for the code. The sample dataset is CC BY 4.0.
