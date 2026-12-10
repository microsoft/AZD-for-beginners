FROM node:26-alpine

WORKDIR /app

COPY package*.json ./
ARG NPM_CONFIG_REGISTRY=https://registry.npmjs.org
RUN npm ci --omit=dev

COPY app.js .

USER node

EXPOSE 8080

CMD ["node", "app.js"]
