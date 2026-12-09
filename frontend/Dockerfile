FROM node:20-alpine

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install

COPY . .
RUN npm run build && chown -R node:node /app

USER node

CMD ["npm", "start"]
