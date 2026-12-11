---
layout: page
title: CEA Irrigation System
description: Four-channel greenhouse irrigation with soil-moisture control and on-device plant detection.
importance: 1
category: "Agricultural Robotics"
img: /assets/img/cea-irrigation-system-cover.png
github: https://github.com/gabe-zhang/cea-irrigation-system
---

This controlled-environment agriculture system uses a Raspberry Pi 5 and Arduino to monitor soil moisture and operate four independent irrigation channels. A desktop interface supports manual and automatic watering, shows sensor readings, and plots watering history. A pan-tilt camera and Google Coral Edge TPU run YOLO plant detection on the device.

{% include figure.liquid path=page.img alt="Hardware diagram linking a Raspberry Pi and Arduino to a camera, sensors, and four pump channels" %}

[GitHub repository]({{ page.github }}) · [Conference slides (PDF)]({{ '/assets/pdf/Low-Cost-Irrigation_Slides.pdf' | relative_url }})
