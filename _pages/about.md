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
        <p>A crop-row route planned from drone imagery differed from a reference line by <strong>4.6 cm on average</strong> over 1.48 km.</p>
      </div>
    </article>
    <article class="research-project">
      {% include figure.liquid path="assets/img/sugarbeet-weed-seg-cover.jpg" alt="Segmentation overlay marking sugarbeets in green and weeds in orange" sizes="112px" %}
      <div>
        <h3><a href="{{ '/projects/weed-segmentation/' | relative_url }}">On-device weed perception</a></h3>
        <p>
          The rover distinguishes sugarbeets from weeds in field images. The optimized model ran <strong>6.64× faster</strong> in testing.
        </p>
      </div>
    </article>
  </div>
</section>
