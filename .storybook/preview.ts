import { definePreview } from "@storybook-astro/framework";
import "../src/styles/global.css";

const preview = definePreview({
  parameters: {
    layout: "fullscreen",
    options: {
      storySort: {
        order: ["Foundation"],
      },
    },
  },
});

export default preview;
