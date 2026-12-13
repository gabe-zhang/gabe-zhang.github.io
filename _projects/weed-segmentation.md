---
layout: page
title: Sugarbeet Weed Detection and Segmentation
description: Crop and weed perception using YOLO26 detection and pixel-level segmentation on Jetson Xavier NX.
importance: 0
category: "Computer Vision"
img: /assets/img/sugarbeet-weed-seg-cover.jpg
github: https://github.com/gabe-zhang/sugarbeet-weed-segmentation
---

I built the crop and weed perception pipeline and optimized ERFNet for on-device inference with TensorRT FP16.

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://github.com/gabe-zhang/sugarbeet-weed-detection">Detection code</a></li>
  <li><a href="{{ page.github }}">Segmentation code</a></li>
  <li><a href="{{ page.github }}/tree/brain">Jetson deployment branch</a></li>
</ul>

## From field images to crop and weed labels

Both pipelines use [PhenoBench](https://www.phenobench.org/) for training. YOLO26n detects plants with bounding boxes. The segmentation pipeline labels individual pixels as soil, sugarbeet, or weed using ERFNet or DeepLabV3+ for semantic segmentation, with YOLO26 options for instance and panoptic segmentation.

{% assign comparison_sizes = "(min-width: 1000px) 470px, (min-width: 576px) 45vw, 95vw" %}
<div class="row">
  <div class="col-sm-6">
    {% include figure.liquid path="assets/img/sugarbeet-weed-field.jpg" alt="Overhead view of sugarbeets and weeds growing in a field" caption="Original field image." sizes=comparison_sizes zoomable=true %}
  </div>
  <div class="col-sm-6">
    {% include figure.liquid path=page.img alt="The same field image with sugarbeets marked in green and weeds in orange" caption="Segmentation output. Green marks sugarbeets and orange marks weeds." sizes=comparison_sizes zoomable=true %}
  </div>
</div>

## Jetson benchmark

I benchmarked ERFNet at **1920 × 1080** on a **Jetson Xavier NX**. TensorRT FP16 reduced average model inference time from **717.9 ms to 83.6 ms**, an **8.6× speedup** over PyTorch. The timing covers the model’s forward pass.

| Runtime       | Average inference per image |
| ------------- | --------------------------: |
| PyTorch       |                    717.9 ms |
| TensorRT FP32 |                    309.3 ms |
| TensorRT FP16 |                     83.6 ms |
