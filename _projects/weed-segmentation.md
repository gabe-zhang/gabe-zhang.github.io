---
layout: page
title: Sugarbeet Weed Detection and Segmentation
description: On-device vision that distinguishes sugarbeets from weeds in field images.
importance: 0
category: "Computer Vision"
img: /assets/img/sugarbeet-weed-seg-cover.jpg
github: https://github.com/gabe-zhang/sugarbeet-weed-segmentation
---

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://github.com/gabe-zhang/sugarbeet-weed-detection">Detection code</a></li>
  <li><a href="{{ page.github }}">Segmentation code</a></li>
  <li><a href="{{ page.github }}/tree/brain">Jetson deployment branch</a></li>
</ul>

I built a vision pipeline that helps the rover distinguish sugarbeets from weeds and locate weeds in field images.

## What the rover sees

The system can locate plants with bounding boxes or label each pixel as soil, sugarbeet, or weed.

{% assign comparison_sizes = "(min-width: 1000px) 470px, (min-width: 576px) 45vw, 95vw" %}
<div class="row">
  <div class="col-sm-6">
    {% include figure.liquid path="assets/img/sugarbeet-weed-field.jpg" alt="Overhead view of sugarbeets and weeds growing in a field" caption="Original field image." sizes=comparison_sizes zoomable=true %}
  </div>
  <div class="col-sm-6">
    {% include figure.liquid path=page.img alt="The same field image with sugarbeets marked in green and weeds in orange" caption="Segmentation output. Green marks sugarbeets and orange marks weeds." sizes=comparison_sizes zoomable=true %}
  </div>
</div>

## Results

- **Model speed:** The optimized model ran **6.64× faster** than the original.
- **Recorded replay:** The detection pipeline processed **5.32 frames per second** and returned usable detections within **236 ms** for 95% of processed frames. The replay excludes live camera capture and transport.

## Technical details

Both pipelines use [PhenoBench](https://www.phenobench.org/) for training. The detector uses YOLO26n. The segmentation code supports ERFNet and DeepLabV3+ for semantic segmentation and YOLO26 for instance and panoptic segmentation.

### Model benchmark

I timed the ERFNet GPU forward pass on 47 field frames at 1920 × 1080 and batch size 1 on a Jetson Xavier NX.

<div class="table-responsive" markdown="1">

| Runtime       | Mean GPU forward pass per frame |
| ------------- | ------------------------------: |
| PyTorch FP32  |                        600.4 ms |
| TensorRT FP32 |                        332.5 ms |
| TensorRT FP16 |                         90.4 ms |

</div>

TensorRT FP16 matched the original PyTorch predictions on **99.96% of pixels**. This measures agreement with the original model. Segmentation accuracy requires comparison with labeled images.

### Replay setup

The Jetson ran in 20 W mode with 1920 × 1080 input and batch size 1. After a 60-second warmup, I ran three 60-second trials, looping 275 NDSU field JPEGs at a simulated 30 frames per second. The detector took the latest available frame when ready and skipped 82.2% of simulated arrivals.

Median time from simulated arrival to completed detections was 202 ms. From JPEG decoding through completed detections, the median was 183 ms.

**Reproduction note.** The benchmark harness cast model inputs to FP16 to match the TensorRT engine.
