# Forge product direction

Forge is a desktop shell for creative applications used by people and their agents. Users install apps from the Store and switch among them in the shell. Providers, skills and context settings belong to the shell and are shared by the apps.

## App scope

The [Desktop release script](https://github.com/designizen/desktop/blob/b0596374f47ae9341497c0582226bbb26387d13a/scripts/release.py) packages Graphics, Designs, Layers, UIUX, Boards, Photos, Waves and Films. This records build configuration. Check Desktop's release and acceptance evidence before making availability claims.

The accepted November 2026 direction brought Designs, UIUX, Graphics, Whiteboards and Diagrams into Forge and named Layers, Models, Films, Waves, Photos and Slides as future additions. That record predates the current packaging list. Treat the supplied marks for Whiteboards, Diagrams, Models and Slides as design material, and track their implementation and release status in Desktop. The source uses both Whiteboards and Boards as labels, so published product copy should use the actual app name for the release it describes.

## Architecture and commercial direction

The shell hosts apps with a child-process backend using JSON-RPC over standard input and output and a UI served by the shell. Desktop owns the installer, signed packages, Store catalogue, shared SDK and the runtime. It uses Stackpress Rust, Leptos and Tauri. The [Desktop implementation KB](https://github.com/designizen/desktop/blob/main/.agents/context/index.md) owns current contracts and verification evidence.

Read [business model and pricing](business-model.md) for approved commercial direction and [brand identity](brand.md) for the inherited shell and creative app marks.
