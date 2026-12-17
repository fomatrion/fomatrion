# Fomatrion product direction

Fomatrion Desktop is a shell for creative applications used by people and their agents. Users install apps from the Store and switch among them in the shell. Providers, skills and context settings belong to the shell and are shared by the apps.

## App scope

The [Desktop release script](https://github.com/fomatrion/desktop/blob/main/scripts/release.py) packages Graphics, Designs, Layers, UIUX, Boards, Photos, Waves and Films. This records build configuration. Check [Desktop release and acceptance evidence](https://github.com/fomatrion/desktop/blob/main/.agents/context/fomatrion-releases.md) before making availability claims.

The accepted November 2026 direction grouped Designs, UIUX, Graphics, Whiteboards and Diagrams in the same desktop workspace and named Layers, Models, Films, Waves, Photos and Slides as future additions. Track their implementation and release status in Desktop. Confirm which name appears in the target release when writing about Boards or Whiteboards.

## Architecture and commercial direction

The shell hosts apps with a child-process backend using JSON-RPC over standard input and output and a UI served by the shell. Desktop owns the installer, signed packages, Store catalogue, shared SDK and the runtime. It uses Stackpress Rust, Leptos and Tauri. The [Desktop implementation KB](https://github.com/fomatrion/desktop/blob/main/.agents/context/index.md) owns current contracts and verification evidence.

Read [business model and pricing](business-model.md) for approved commercial direction and [Fomatrion brand direction](brand.md) for the current identity and app marks. Fomatrion Direction uses Fomatrion Desktop in its communications and shows ten app identities. Check actual product naming, feature claims and availability against the release evidence above.
