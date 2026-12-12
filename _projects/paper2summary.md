---
layout: page
title: Paper2Summary
description: Local scientific paper summarization with a LoRA-tuned Llama model and retrieval-based Q&A.
importance: 1
category: "LLM/NLP"
img: /assets/img/paper2summary-cover.jpg
github: https://github.com/gabe-zhang/paper2summary
---

<ul class="project-resources" aria-label="Project resources">
  <li><a href="https://www.youtube.com/watch?v=SqDGsJR9OOI">Video</a></li>
  <li><a href="{{ page.github }}">Code</a></li>
</ul>

### Quick Summary

- Fine-tuned Llama-3.2-1B-Instruct on 20,000 arXiv papers, updating 0.07% of the model’s parameters (~850,000) in about 28 hours on one RTX A6000. The model supports a 10,000-token context.
- Achieved +51% ROUGE-2 and +37% ROUGE-3 improvement over base model on 6,440-sample test set

Tools: Python, PyTorch, PEFT, Hugging Face, Weights & Biases

### Video

 <style>
    .video-container {
        position: relative;
        padding-bottom: 56.25%; /* 16:9 Aspect Ratio */
        height: 0;
        overflow: hidden;
    }
    .video-container iframe {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border: none;
    }
</style>
<div class="video-container">
<iframe 
    src="https://www.youtube.com/embed/NsxGwMrflAE" 
    title="Paper2Summary single-document Q&A"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
    allowfullscreen>
</iframe>
</div>
