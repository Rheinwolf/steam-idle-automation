// Bundles the stand-in for Steam (steam.tsx). The plugin itself is the real dist/index.js.
import commonjs from "@rollup/plugin-commonjs";
import json from "@rollup/plugin-json";
import resolve from "@rollup/plugin-node-resolve";
import replace from "@rollup/plugin-replace";
import typescript from "@rollup/plugin-typescript";

export default {
  input: "preview/steam.tsx",
  output: { file: "preview/out/steam.js", format: "iife" },
  plugins: [
    replace({ preventAssignment: true, "process.env.NODE_ENV": JSON.stringify("production") }),
    resolve({ browser: true }),
    commonjs(),
    json(),
    typescript({ tsconfig: "preview/tsconfig.json" }),
  ],
};
