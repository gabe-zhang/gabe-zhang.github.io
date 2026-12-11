---
layout: page
title: Sugarbeet Weed Detection and Segmentation
description: Crop and weed perception using YOLO26 detection and pixel-level segmentation on Jetson Xavier NX.
importance: 0
category: "Computer Vision"
img: /assets/img/sugarbeet-weed-seg-cover.jpg
github: https://github.com/gabe-zhang/sugarbeet-weed-segmentation
---

These two repositories use PhenoBench field imagery to distinguish sugarbeets from weeds for precision agriculture.

### Object detection

The detection pipeline converts PhenoBench annotations into bounding-box labels and trains YOLO26n to locate sugarbeets and weeds. [Detection repository](https://github.com/gabe-zhang/sugarbeet-weed-detection)

### Segmentation and edge deployment

The segmentation pipeline classifies pixels as soil, sugarbeet, or weed. It supports semantic segmentation with ERFNet and DeepLabV3+, and instance and panoptic segmentation with YOLO26. On Jetson Xavier NX, a benchmark measured ERFNet inference at 84 ms with TensorRT FP16, down from 718 ms. [Segmentation repository]({{ page.github }}) · [Jetson deployment branch]({{ page.github }}/tree/brain)
