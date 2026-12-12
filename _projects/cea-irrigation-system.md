---
layout: page
title: CEA Irrigation System
description: Four-channel greenhouse irrigation with soil-moisture control and on-device plant detection.
importance: 1
category: "Agricultural Robotics"
img: /assets/img/cea-irrigation-system-cover.png
github: https://github.com/gabe-zhang/cea-irrigation-system
---

<ul class="project-resources" aria-label="Project resources">
  <li><a href="{{ page.github }}">Code</a></li>
  <li><a href="{{ '/assets/pdf/Low-Cost-Irrigation_Slides.pdf' | relative_url }}">Slides (PDF)</a></li>
</ul>

From the desktop interface, operators can switch between manual and automatic watering, monitor sensor readings, and review watering history. A Raspberry Pi 5 and Arduino handle sensing and pump control. A pan-tilt camera captures images for the YOLO detector, which runs on a Google Coral Edge TPU.

{% include figure.liquid path=page.img alt="Hardware diagram linking a Raspberry Pi and Arduino to a camera, sensors, and four pump channels" %}
