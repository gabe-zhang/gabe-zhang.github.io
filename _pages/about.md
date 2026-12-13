---
layout: about
title: About
permalink: /
native_name: 章远
bio: |
  I’m a Mechanical Engineering Ph.D. student at North Dakota State University. I develop computer vision and navigation systems that help agricultural robots follow crop rows and identify weeds in real time.

profile:
  image: profile.jpg
  alt: Portrait of Yuan (Gabriel) Zhang
  image_circular: false # crops the image to make it circular

announcements:
  enabled: true
  scrollable: true
  limit: 3
selected_papers: true
social: true # includes social icons at the bottom of the page
---

<section class="research-projects" aria-labelledby="research-heading">
  <h2 id="research-heading">Research</h2>
  <div class="research-project-list">
    <article class="research-project">
      {% include figure.liquid path="assets/img/publication_preview/waypoint-field-route.jpg" alt="Red waypoints trace a serpentine route through crop rows" sizes="112px" %}
      <div>
        <h3><a href="{{ '/projects/agri-waypoint-generator/' | relative_url }}">Field navigation</a></h3>
        <p>
          Agri-Waypoint Generator uses drone imagery to plan crop-row routes for the Farm-ng Amiga without a manual teach run.
          I compared the generated path with an AB-line baseline I aligned visually to the crop rows.
        </p>
      </div>
    </article>
    <article class="research-project">
      {% include figure.liquid path="assets/img/sugarbeet-weed-seg-cover.jpg" alt="Segmentation overlay marking sugarbeets in green and weeds in orange" sizes="112px" %}
      <div>
        <h3><a href="{{ '/projects/weed-segmentation/' | relative_url }}">On-device weed perception</a></h3>
        <p>
          The sugarbeet perception pipeline uses a Jetson Xavier NX to distinguish crops from weeds in field imagery.
          I optimized inference with TensorRT FP16 and measured the speedup on field images.
        </p>
      </div>
    </article>
  </div>
</section>
