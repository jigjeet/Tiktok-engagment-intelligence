# TikTok Engagement Intelligence

**Jigjeet Yoezer** · [GitHub profile](https://github.com/jigjeet) · Python, pandas, Plotly, Streamlit and scikit-learn

Does account verification help explain video engagement? Across 19,084 videos, unverified accounts appeared to have higher engagement. Once I compared videos of the same content type, that gap almost disappeared.

## What changed when I grouped videos by content?

Each cell shows the average engagement rate per video and the number of videos in that group.

| Content | Unverified accounts | Verified accounts |
| --- | ---: | ---: |
| All videos | 33.48% (17,884) | 28.91% (1,200) |
| Claim | 39.87% (9,399) | 40.72% (209) |
| Opinion | 26.40% (8,485) | 26.42% (991) |

The groups had different content mixes. Just over half of the unverified group’s videos were claims (9,399 of 17,884), compared with about one in six in the verified group (209 of 1,200). Claims averaged 39.89% engagement and opinions averaged 26.40%. This mix helps explain why the overall comparison looks different from both within-category comparisons.

**For a marketing team:** Compare creators within similar content categories before shortlisting them. To test whether presentation matters, try two versions of the same topic with comparable audiences and measure engagement over the same time window. The observed differences alone cannot establish causation.

## Explore the dashboard

1. Open **Overview** with the sidebar filter set to **All** to see the video counts, average rates and breakdown of interactions.
2. Open **Engagement**. Switch between **claim** and **opinion** and hover over the bars to compare group sizes.
3. Check **Machine Learning** for test results, then use **Simulator** to change duration, verification and content type. The simulator has its own controls.
4. Open **Strategy** for ideas to test in a campaign.

## How I measured engagement

I removed 298 incomplete records from 19,382 rows, leaving 19,084 videos. For each video, I calculated:

```text
Engagement rate (%) = 100 × (likes + comments + shares) / views
```

Each video contributes equally to the mean of 33.19%. The median was 31.57%. The rate counts interactions per 100 views. One viewer can perform more than one action.

## How well did the models predict individual videos?

I used video duration, verification status and content type to train two regression models on 15,267 videos and evaluate them on 3,817 held-out videos.

| Model | Test MAE (percentage points) | Test RMSE (percentage points) | Test R² |
| --- | ---: | ---: | ---: |
| Linear regression | 16.93 | 20.10 | 0.1040 |
| Random forest | 17.04 | 20.25 | 0.0906 |

Linear regression performed slightly better, but its predictions missed the actual rate by 16.93 percentage points on average in absolute terms. The simulator uses rounded coefficients from this model to illustrate scenarios. Individual forecasts are too uncertain for campaign commitments.

The dashboard displays saved evaluation results. Changing the sidebar filter updates the descriptive charts and leaves model scores unchanged.

## Run locally

Use Python 3.12 and open a terminal in the project folder. The dashboard requires a separately obtained copy of the original workbook, named `tiktok_dataset.xlsx`, beside `dashboard.py`. Keep the theme file at `.streamlit/config.toml`.

```bash
python -m pip install -r requirements.txt
python -m streamlit run dashboard.py
```

**Data scope:** This educational analysis describes the workbook used for the project. Its sampling method and redistribution terms are unconfirmed. The figures should not be treated as TikTok-wide benchmarks.

## Dataset Source

- Dataset: TikTok User Engagement Data
- Uploaded by: Yakhyojon
- Platform: Kaggle
- Original records: 19,382
- Cleaned records: 19,084
- License: CC0 1.0 Public Domain

[Access Original Dataset](https://www.kaggle.com/datasets/yakhyojon/tiktok)

The original CSV dataset was converted to Excel
for this educational business intelligence project.

Findings are specific to this dataset and should
not be interpreted as platform-wide TikTok benchmarks.


## 🚀 Live Interactive Dashboard

[![Open Dashboard](https://img.shields.io/badge/Streamlit-Launch%20Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://jigjeet-tiktok-analytics.streamlit.app/)

Explore an interactive analysis of 19,084 TikTok videos,
including engagement patterns, statistical hypothesis
testing, machine learning models and an engagement
prediction simulator.

[View Live Dashboard](https://jigjeet-tiktok-analytics.streamlit.app/)

