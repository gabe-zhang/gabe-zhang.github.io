---
layout: about
title: About
permalink: /
subtitle:

profile:
  align: right
  image: profile.jpg
  image_circular: false # crops the image to make it circular
  more_info: >
    Yuan (Gabriel) Zhang
    <span class="d-block" lang="zh-Hans">章远</span>

announcements:
  enabled: true
  scrollable: true
  limit: 3
selected_papers: true
social: true # includes social icons at the bottom of the page
---

I am a Ph.D. student in Mechanical Engineering at North Dakota State University (NDSU), where I develop real-time computer vision systems for autonomous agricultural robotics. My work focuses on precision weed control through edge AI deployment on NVIDIA Jetson platforms—achieving 8.6x inference speedup via TensorRT optimization—with multi-process architectures for sensor integration and safety-critical control.

Previously: MS in Machine Learning & Data Science, Northwestern University; BS in Data Science, UC Irvine.

<section class="research-projects" aria-labelledby="research-heading">
  <h2 id="research-heading">Research</h2>
  <div class="research-project-list">
    <article class="research-project">
      {% include figure.liquid path="assets/img/publication_preview/waypoint-field-route.jpg" alt="Red waypoints trace a serpentine route through crop rows" sizes="112px" %}
      <div>
        <h3><a href="{{ '/projects/agri-waypoint-generator/' | relative_url }}">Field navigation</a></h3>
        <p>Agri-Waypoint Generator uses drone imagery to plan crop-row routes for the Farm-ng Amiga without a manual teach run.</p>
      </div>
    </article>
    <article class="research-project">
      {% include figure.liquid path="assets/img/sugarbeet-weed-seg-cover.jpg" alt="Segmentation overlay marking sugarbeets in green and weeds in orange" sizes="112px" %}
      <div>
        <h3><a href="{{ '/projects/weed-segmentation/' | relative_url }}">On-device weed perception</a></h3>
        <p>The sugarbeet perception pipeline uses a Jetson Xavier NX to distinguish crops from weeds in field imagery.</p>
      </div>
    </article>
  </div>
</section>
