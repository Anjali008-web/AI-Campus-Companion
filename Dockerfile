
FROM python:3.13-bookworm

WORKDIR /usr/app

COPY ./backend/ /usr/app/campus-service/

RUN apt-get update && apt-get install -y curl \
    && curl -fsSL grft.dev/get/gg | sh \
    && dpkg -i gg.deb \
    && rm gg.deb \
    && rm -rf /var/lib/apt/lists/*

EXPOSE 80

CMD ["gg", "--modules", "./campus-service/"]
