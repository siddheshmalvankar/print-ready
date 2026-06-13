import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { StaticPage } from "../src/pages/StaticPage";

describe("StaticPage", () => {
  it("renders title", () => {
    render(<StaticPage title="FAQ" />);
    expect(screen.getByRole("heading", { name: "FAQ" })).toBeTruthy();
  });
});
