---
layout: page
title: Agri-Waypoint Generator
description: Plans crop-row navigation routes for the Farm-ng Amiga from drone imagery.
importance: 0
category: "Agricultural Robotics"
img: /assets/img/agri-waypoint-generator-cover.png
github: https://github.com/gabe-zhang/agri-waypoint-generator
---

Agri-Waypoint Generator uses georeferenced UAV imagery to plan routes without manually driving the robot through a teach run. Its desktop interface detects crop rows, builds serpentine routes, and lets operators edit waypoints before exporting them to the Farm-ng Amiga.

{% include figure.liquid path=page.img alt="Waypoint planning interface with a georeferenced aerial image of crop rows" %}

[GitHub repository]({{ page.github }}) · [ASABE paper](https://doi.org/10.13031/aim.202601373) · [Conference slides (PDF)]({{ '/assets/pdf/Waypoint_Generation_Presentation.pdf' | relative_url }})
