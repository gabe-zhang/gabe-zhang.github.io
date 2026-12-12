---
layout: page
title: Agri-Waypoint Generator
description: Plans crop-row navigation routes for the Farm-ng Amiga from drone imagery.
importance: 0
category: "Agricultural Robotics"
img: /assets/img/agri-waypoint-generator-cover.png
github: https://github.com/gabe-zhang/agri-waypoint-generator
---

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://doi.org/10.13031/aim.202601373">Paper</a></li>
  <li><a href="{{ page.github }}">Code</a></li>
  <li><a href="{{ '/assets/pdf/Waypoint_Generation_Presentation.pdf' | relative_url }}">Slides (PDF)</a></li>
</ul>

Operators can prepare routes in advance without first driving the rover through the field to record waypoints.

## Field validation

Over **1,480 m** of field travel, the maximum tracking deviation from the manually driven reference was **0.159 m**.

{% include figure.liquid path="assets/img/publication_preview/waypoint-field-route.jpg" alt="Red waypoints trace a serpentine route through crop rows in an aerial field image" caption="Generated waypoints and U-turns overlaid on drone imagery." max-width="27rem" sizes="(min-width: 462px) 27rem, 95vw" zoomable=true %}

## Planning interface

The desktop interface detects crop rows in georeferenced drone imagery and builds serpentine routes. Operators can edit the waypoints before exporting them to the Farm-ng Amiga.

{% include figure.liquid path=page.img alt="Waypoint planning interface with a georeferenced aerial image of crop rows" %}
