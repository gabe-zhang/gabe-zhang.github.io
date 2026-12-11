FROM ruby:4.0.10-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential git imagemagick jupyter-nbconvert nodejs zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /srv/jekyll

COPY Gemfile Gemfile.lock ./
ENV BUNDLE_FROZEN=true
RUN bundle install --jobs 4 --retry 3

COPY bin/entry_point.sh /usr/local/bin/serve-site
EXPOSE 8080
CMD ["serve-site"]
