---
layout: page
title: "OptiDraft"
description: A champion drafting and recommender system for League of Legends
importance: 1
category: "Data Science"
img: /assets/img/optidraft-cover.png
---

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://optidraft.github.io/optidraft/">Demo</a></li>
  <li><a href="https://github.com/optidraft/lol-draft-pick">Code</a></li>
</ul>

### Quick Summary

- Led the five-person team that designed the system architecture
- Built a robust ETL pipeline processing 36K API-sourced match records with fault tolerance and memory optimization
- Created synergy metrics for team dynamics, achieving 20% win-rate improvement through fine-tuned models (logistic regression, random forest, MLP)
- Launched a public web interface for real-time draft suggestions

Tools: Python (Scikit-learn, Pandas, Matplotlib), PostgreSQL, Jupyter Notebook, GitHub

### Web Interface

The interface works best on desktop.

<iframe src="https://optidraft.github.io/optidraft/" width="100%" height="600px">
  <p>Your browser does not support iframes. You can <a href="https://optidraft.github.io/optidraft/">click the link here</a>.</p>
</iframe>

<script>
  function reloadIframe() {
      var iframe = document.getElementById('pdfViewer');
      iframe.src = iframe.src;
  }

  function checkIframeLoaded() {
      var iframe = document.getElementById('pdfViewer');
      var iframeDoc = iframe.contentDocument || iframe.contentWindow.document;

      if (iframeDoc.readyState == 'complete') {
          if (iframeDoc.body.innerHTML.length == 0) {
              console.log("Iframe failed to load, attempting reload...");
              reloadIframe();
          } else {
              console.log("Iframe loaded successfully");
          }
      } else {
          console.log("Iframe still loading...");
          setTimeout(checkIframeLoaded, 1000);
      }
  }

  window.onload = checkIframeLoaded;
</script>
