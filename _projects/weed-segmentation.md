---
layout: page
title: Sugarbeet Weed Detection and Segmentation
description: Crop and weed perception using YOLO26 detection and pixel-level segmentation on Jetson Xavier NX.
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

Both pipelines use PhenoBench field imagery.

## Jetson benchmark

TensorRT FP16 reduced ERFNet inference time from **718 ms to 84 ms** on a Jetson Xavier NX.

{% include figure.liquid path=page.img alt="Field image with sugarbeets marked in green and weeds in orange" caption="Example segmentation overlay from a sugarbeet field image." max-width="44rem" sizes="(min-width: 734px) 44rem, 95vw" zoomable=true %}

## Object detection

The detection pipeline converts PhenoBench annotations into bounding-box labels and trains YOLO26n to locate sugarbeets and weeds.

## Segmentation and edge deployment

The segmentation pipeline classifies pixels as soil, sugarbeet, or weed. It supports semantic segmentation with ERFNet and DeepLabV3+, and instance and panoptic segmentation with YOLO26.
