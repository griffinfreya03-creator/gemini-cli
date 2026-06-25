---
title: About creating GitHub Apps
shortTitle: About creating apps
intro: 'GitHub Apps let you build integrations to automate processes and extend GitHub''s functionality.'
versions:
  fpt: '*'
  ghes: '*'
  ghec: '*'
redirect_from:
  - /apps/creating-github-apps/creating-github-apps/about-apps
  - /apps/building-integrations/setting-up-a-new-integration
  - /apps/building-integrations
  - /apps/getting-started-with-building-apps
  - /apps/about-apps
  - /developers/apps/about-apps
  - /developers/apps/getting-started-with-apps/about-apps
  - /apps/creating-github-apps/setting-up-a-github-app/about-creating-github-apps
category:
  - Understand GitHub Apps
---

## About GitHub Apps

A GitHub App is a type of integration you can build to interact with and extend GitHub's functionality. Unlike OAuth apps, GitHub Apps can act independently of a user and offer built-in webhooks and fine-grained permissions, making them ideal for automation and integration tasks.

### When to use a GitHub App

GitHub Apps provide flexibility and reduce friction in your processes without requiring you to sign in a user or create a service account. Common use cases include:

- **Automating tasks or background processes** — Build workflows that respond to GitHub events, such as reviewing code or managing issues.
- **Sign in with GitHub** — Allow users to authenticate using their GitHub account to establish their identity in your ecosystem.
- **Developer tools** — Create tools that let developers work with GitHub by signing into your app, which then acts on their behalf.
- **Integrating external services** — Connect your tool or service with GitHub to streamline your workflow.

### How GitHub Apps differ from OAuth apps

Both GitHub Apps and OAuth apps use OAuth 2.0 and can act on behalf of a user. However, GitHub Apps offer additional capabilities:

| Feature | GitHub Apps | OAuth apps |
|---------|------------|-----------|
| Can act independently of a user | ✓ | ✗ |
| Built-in webhooks | ✓ | ✗ |
| Fine-grained permissions | ✓ | Limited |
| Installation on organizations and personal accounts | ✓ | ✓ |

### Installation and scope

GitHub Apps can be installed directly on organizations and personal accounts and granted access to specific repositories. Each app defines which actions it can perform through its configured permissions.

- **Private apps** can only be installed on the account that owns the app.
- **Public apps** can be installed by other accounts. Only enterprise members can sign in to enterprise-owned apps.

### Managing GitHub App settings

By default, only organization owners can manage the settings of GitHub Apps in an organization. To grant additional users permission to change developer settings, owners can assign **GitHub App manager** permissions. GitHub App managers can change app settings but cannot manage third-party applications. For more information, see [Roles in an organization](/en/organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization#github-app-managers).

## Building a GitHub App

The process for building a GitHub App involves four main steps:

### 1. Register your GitHub App

Start by registering a GitHub App to obtain the credentials you'll need for authentication. For more information, see [Registering a GitHub App](/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app).

### 2. Write code for your app

Write code to add functionality to your GitHub App using the credentials from your registration. The development process depends on how your app will authenticate:

- For information about writing code, see [About writing code for a GitHub App](/en/apps/creating-github-apps/writing-code-for-a-github-app/about-writing-code-for-a-github-app).
- For authentication details, see [About authentication with a GitHub App](/en/apps/creating-github-apps/authenticating-with-a-github-app/about-authentication-with-a-github-app).

### 3. Host your app

Your app needs to run somewhere. Where you host it depends on your app's type:

- **Web apps or servers** — Deploy to a server like [Azure App Service](https://azure.microsoft.com/products/app-service/).
- **Client-side apps** — Install directly on a user's device.

### 4. Install your app

Install your GitHub App on your organization or personal account to make it active. Your app's visibility determines where it can be installed:

- **Private apps** — Install only on the owning account.
- **Public apps** — Other accounts can install it.

For installation details, see [Installing your own GitHub App](/en/apps/using-github-apps/installing-your-own-github-app) and [Sharing your GitHub App](/en/apps/sharing-github-apps/sharing-your-github-app).

## Understanding what type of GitHub App to build

Choose your app's design based on the functionality you want to provide. GitHub Apps can operate in multiple ways.

### Apps that act on behalf of a user (user-to-server)

Use user access tokens when your app should take actions on behalf of an authenticated user. The app can only perform actions that both the app's permissions and the user's permissions allow.

**When to use this pattern:**
- The user must authorize the app before it can take action.
- Actions should reflect the user's identity and permissions.

**Examples:**
- A GitHub App that uses GitHub as an identity provider for your ecosystem.
- A GitHub App that adds a service on top of GitHub that would be useful to users. You can share it via GitHub Marketplace or by making it public.

For more information, see [Authenticating with a GitHub App on behalf of a user](/en/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-with-a-github-app-on-behalf-of-a-user).

### Apps that act on their own behalf (server-to-server)

Use installation access tokens when your app should take actions independently of any user. The app can only perform actions that its configured permissions allow.

**When to use this pattern:**
- Your app needs to operate autonomously.
- No user authorization is required for the app to take action.

**Examples:**
- A GitHub App that uses webhooks to react to events based on specific criteria. For example, you could create an automation that reviews [requests for fine-grained personal access tokens](/en/rest/orgs/personal-access-tokens?apiVersion=2022-11-28#review-requests-to-access-organization-resources-with-fine-grained-personal-access-tokens) according to a defined policy.
- A GitHub App that helps repository contributors by posting helpful resources after a contributor creates a pull request or makes a comment.
- A GitHub App that generates short-lived tokens for other CI/CD tools or to pull information from a repository.

For more information, see [Authenticating as a GitHub App installation](/en/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-as-a-github-app-installation).

### Apps that respond to webhooks

If your app should respond to events on GitHub, subscribe to webhooks. For example, your app could leave a comment when a pull request is opened.

For more information, see [Using webhooks with GitHub Apps](/en/apps/creating-github-apps/setting-up-a-github-app/using-webhooks-with-github-apps).

### Apps with specific permissions

When you set up your GitHub App, select specific permissions that determine what the app can do through the GitHub API, what it can do on behalf of a signed-in user, and which webhooks it can receive.

For more information, see [Choosing permissions for a GitHub App](/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app).

## Next steps

- Ready to get started? See [Registering a GitHub App](/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app).
- Want to learn more? Explore [About authentication with a GitHub App](/en/apps/creating-github-apps/authenticating-with-a-github-app/about-authentication-with-a-github-app).