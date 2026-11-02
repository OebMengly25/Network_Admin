FROM nginx:stable-alpine


RUN rm -if /usr/share/nginx/html/*

COPY ./build/web /usr/share/nginx/html

CMD ["nginx", "-g", "daemon off;"]

EXPOSE 80