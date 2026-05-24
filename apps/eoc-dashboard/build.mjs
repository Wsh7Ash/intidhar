import { mkdirSync, copyFileSync } from "node:fs";

mkdirSync("dist", { recursive: true });
for (const file of ["index.html", "app.js", "styles.css"]) {
  copyFileSync(file, `dist/${file}`);
}
console.log("static UI build complete");
