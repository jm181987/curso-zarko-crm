FROM python:3.12-slim AS social-image
WORKDIR /build
RUN pip install --no-cache-dir "Pillow>=12,<13"
COPY logo.webp generate-og.py ./
RUN python generate-og.py

FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
COPY logo.webp /usr/share/nginx/html/logo.webp
COPY --from=social-image /build/og-image.png /usr/share/nginx/html/og-image.png
EXPOSE 80
