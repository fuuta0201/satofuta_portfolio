import { expect, userEvent, within } from "storybook/test";
import SiteHeader from "./SiteHeader.astro";

const meta = {
  title: "Foundation/SiteHeader",
  component: SiteHeader,
  args: {
    currentPath: "/works",
    socialLinks: [
      {
        label: "GitHub",
        href: "https://github.com/fuuta0201",
        accessibleLabel: "Futa SatoのGitHubプロフィール（新しいタブで開く）",
      },
    ],
  },
};

export default meta;

export const WorksCurrent = {
  play: async ({ canvasElement }: { canvasElement: HTMLElement }) => {
    const canvas = within(canvasElement);
    const wordmark = canvas.getByRole("link", {
      name: "FS — Futa Sato トップへ",
    });
    const works = canvas.getByRole("link", { name: "Works" });
    const github = canvas.getByRole("link", {
      name: "GitHub — Futa SatoのGitHubプロフィール（新しいタブで開く）",
    });

    await expect(works).toHaveAttribute("aria-current", "page");
    await expect(github).toHaveAttribute("rel", "noreferrer");

    await userEvent.tab();
    await expect(wordmark).toHaveFocus();
    await userEvent.tab();
    await expect(canvas.getByRole("link", { name: "About" })).toHaveFocus();
  },
};
