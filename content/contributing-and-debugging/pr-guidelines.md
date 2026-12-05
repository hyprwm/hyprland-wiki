---
weight: 30
title: PR guidelines
---

## PR Requirements

- Clean, not hacky code
- Described changes and _why_ they were there
- Following the style (see below)

## AI Policy

It is **mandatory** to follow our [AI Policy](https://github.com/hyprwm/.github/blob/main/policies/AI_USAGE.md).
Failure to do so may lead to being banned from opening any PRs in the future!

## Commits

### Naming

Please use `area/component: description` or `area: description` for broad changes.
The area is usually the name of the first directory you are in after `src/`.

Component segments must be nonempty and lowercase, with at most two slashes.
The entire title must be at most 72 characters.

Write your commit descriptions imperatively, starting with the action (e.g. "add", "fix", "preserve").
Some examples:

- `config/lua: fix missing type check for some_function`
- `output/monitor: add a cool_thing setting for a cool thing`
- `managers/seat: cleanup old definitions`

If you have badly named commits, you will be asked to rebase and rename them.

### Bisect-ability

The build process must be able to complete successfully at every point in your PR's commit sequence.
This allows us (and you) to more easily identify exactly where and when things break, via `git bisect` for example.

> [!NOTE]
> This applies even if you push your commits in batches!
> Yes, CI will only run on the last commit in a batch, but for future bisection it is important that all intermediate commits can build too.

Also, if you change your approach during the writing or review process, please squash and rebase or otherwise rearrange history so that your PR's commit sequence is sensible.
In particular, avoid touching lines of code and then reverting them, since this just pollutes blame.

## Code Style

Please read this if you are submitting a PR, in order to minimize the amount of style nits received, and save the time for the maintainers.

### Before you submit

Make sure you ran clang-format: `make format-fix`

Check if your changes don't violate `clang-tidy`.
Usually this is built into your IDE.

### Clang-format

This is non-negotiable.
Your code **must** be formatted.

### Clang-tidy

Clang-tidy violations are not hard requirements, but please try to minimize them, and _only_ ignore them if it's absolutely necessary.

It is tweaked so that in 99% of cases you absolutely should fix it.

### Testing

Please check the [Tests](../tests) page for information about tests in Hyprland, and related projects.

No test regressions is a _must_, while new tests are _required_ if possible to test (e.g., graphical stuff is not testable).

### Other

Some stuff clang-tidy/clang-format won't catch:
- No uninitialized _primitives_ (int, float, double, size_t, etc.)
- No short if braces. if your if/else body contains 1 _line_ (not 1 statement) do not put `{}` around it.
  - The above rule does not apply to loops, etc.
- Consider adding a `;` inside of empty function bodies
- Whenever you're initializing vectors arrays or maps with a lot of elements, add a `,` after the last element to make the styling nicer
- Consider forward-declaring things in headers if possible instead of including. Speeds up compile times.
- no `using namespace std;`, and `using namespace (anything else)` is only allowed in source files, not headers.
- prefer guards rather than nesting. `if(!valid) return;` is much better than `if (valid) { /* a billion things */ }`

### Naming conventions

The code should use `camelCase`, with an `m_` prefix if the variable is a member of a class (not a struct).

Additionally:
- classes have a prefix of `C`: `CMyClass`
- structs have a prefix of `S`: `SMyStruct`
- interfaces have a prefix of `I`: `IMyInterface`
- global pointers for singletons have a prefix of `g_`: `g_someManager`
- constant variables are in CAPS: `const auto MYVARIABLE = ...`

## General code requirements

### No raw pointers

This is a simple rule --- don't use raw pointers (e.g., `CMyClass*`) unless _absolutely necessary_.
You have `UP`, `SP` and `WP` at your disposal.
These are unique, shared and weak pointers respectively.

### No malloc

Unless absolutely necessary, do not use `malloc`/`free`.
You _will_ forget to free the memory.

### Avoid dubious cleanups

If a function is a C-style allocator (e.g., `some_c_call_make_new()`), it will likely require a `some_c_call_free()`.
In these cases, either:
- wrap the thing in a C++ class, or
- if used only within one function, use a `CScopeGuard` to always free it when the function exits.

### Use the STL

Generally, use the STL instead of trying to reinvent the wheel.

### Use hyprutils

Hyprutils provides a lot of utilities that are well-suited for Hyprland (and other hypr\* projects) specifically.
Use them.

### No absolute includes from /src

Imagine this scenario:

```
src/
   a/
      a.hpp
   b/
      b.hpp
```

If you are in `a.hpp` and want to include `b.hpp`, you _must_ use `../b/b.hpp`, and _cannot_ use `b/b.hpp`.
The latter will break plugins.

One exception you might notice in the code is absolute paths from the root are allowed (e.g., `protocols/some-protocol.hpp`)
