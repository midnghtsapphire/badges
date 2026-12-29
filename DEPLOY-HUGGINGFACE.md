# Publish this showcase as a Hugging Face Space

The files are ready for a static Space: `README.md` starts with the Space settings (`sdk: static`), and `index.html` is the page the Space serves.

This step needs a sign-in to the Hugging Face account @LivingAloha. It was not done yet because no Hugging Face write login was available.

## Option A: upload from a computer signed in to Hugging Face (one command)

1. Sign in once: `hf auth login` (paste a write token from the Hugging Face account settings).
2. From a copy of this repository, run:

```bash
hf upload LivingAloha/badges . . --repo-type space --space-sdk static
```

The Space will be at https://huggingface.co/spaces/LivingAloha/badges

## Option B: create the Space on the website, then import

1. On https://huggingface.co/new-space choose **Static** as the SDK, name it `badges`, owner `LivingAloha`, visibility Public.
2. In the Space, open **Files**, then **Add file**, then **Upload files**, and upload the contents of this repository.

## Option C: link the Space to this GitHub repository

In the Space settings, connect the GitHub repository so the Space updates when the repository changes. This needs the GitHub repository to be public, or a GitHub connection on the Hugging Face account.
