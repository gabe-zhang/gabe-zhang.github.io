---
layout: page
title: Agri-Waypoint Generator
description: Plans crop-row navigation routes for the Farm-ng Amiga from drone imagery.
importance: 0
category: "Agricultural Robotics"
img: /assets/img/agri-waypoint-generator-cover.png
github: https://github.com/gabe-zhang/agri-waypoint-generator
---

I built the desktop planner and waypoint generation workflow. Operators can prepare a route without first driving the rover through the field to record waypoints.

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://doi.org/10.13031/aim.202601373">Paper</a></li>
  <li><a href="{{ page.github }}">Code</a></li>
  <li><a href="{{ '/assets/pdf/Waypoint_Generation_Presentation.pdf' | relative_url }}">Slides (PDF)</a></li>
</ul>

## From drone imagery to a rover route

1. Load a georeferenced drone image and select the part of the field to cover.
2. Detect crop rows and generate waypoints that connect the rows with U-turns.
3. Review and edit the route in the desktop planner, then export it to the Amiga.

## Path comparison

I plotted the baseline by placing the two endpoints of an AB line on the drone imagery and aligning it visually with the crop rows. I then compared that baseline with the path generated automatically from detected rows. Across **1,480 m** of route, the maximum deviation was **0.159 m** and the mean absolute deviation was **0.046 m**.

{% include figure.liquid path="assets/img/publication_preview/waypoint-field-route.jpg" alt="Red waypoints trace a serpentine route through crop rows in an aerial field image" caption="Generated waypoints and U-turns overlaid on drone imagery." max-width="27rem" sizes="(min-width: 462px) 27rem, 95vw" zoomable=true %}

## Planning interface

{% include figure.liquid path=page.img alt="Waypoint planning interface with a georeferenced aerial image of crop rows" caption="The desktop planner shows the field image and geographic coordinates for reviewing waypoints before export." %}
