import { type RouteConfig, index, route } from "@react-router/dev/routes";

export default [
  index("routes/home.tsx"),
  route("professionals", "routes/professionals/index.tsx"),
  route("professionals/add", "routes/professionals/add.tsx"),
] satisfies RouteConfig;
