# CI run for PR #3 at the approved head (63cc5a1)

- Run: https://github.com/nashorn74/verified-agentic-coding-sample/actions/runs/48993431871
- Saved because GitHub Actions logs expire.

```text
Backend	Set up job	﻿2026-12-12T15:46:21.2375043Z Current runner version: '2.338.2'
Backend	Set up job	2026-12-12T15:46:21.2402324Z ##[group]Runner Image Provisioner
Backend	Set up job	2026-12-12T15:46:21.2403306Z Hosted Compute Agent
Backend	Set up job	2026-12-12T15:46:21.2403966Z Version: 20261111.635
Backend	Set up job	2026-12-12T15:46:21.2404598Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Backend	Set up job	2026-12-12T15:46:21.2405391Z Build Date: 2026-11-11T01:49:01Z
Backend	Set up job	2026-12-12T15:46:21.2406088Z Worker ID: {26652b8c-e238-4edc-8b92-12d2fc8d9f81}
Backend	Set up job	2026-12-12T15:46:21.2406870Z Region: westus
Backend	Set up job	2026-12-12T15:46:21.2407571Z Cloud: Azure
Backend	Set up job	2026-12-12T15:46:21.2408116Z ##[endgroup]
Backend	Set up job	2026-12-12T15:46:21.2409678Z ##[group]Operating System
Backend	Set up job	2026-12-12T15:46:21.2410346Z Ubuntu
Backend	Set up job	2026-12-12T15:46:21.2410855Z 24.04.5
Backend	Set up job	2026-12-12T15:46:21.2411469Z LTS
Backend	Set up job	2026-12-12T15:46:21.2412185Z ##[endgroup]
Backend	Set up job	2026-12-12T15:46:21.2412790Z ##[group]Runner Image
Backend	Set up job	2026-12-12T15:46:21.2413430Z Image: ubuntu-24.04
Backend	Set up job	2026-12-12T15:46:21.2414014Z Version: 20261129.29.1
Backend	Set up job	2026-12-12T15:46:21.2415166Z Included Software: https://github.com/actions/runner-images/blob/ubuntu24/20261129.29/images/ubuntu/Ubuntu2404-Readme.md
Backend	Set up job	2026-12-12T15:46:21.2416940Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu24%2F20261129.29
Backend	Set up job	2026-12-12T15:46:21.2417976Z ##[endgroup]
Backend	Set up job	2026-12-12T15:46:21.2419090Z ##[group]GITHUB_TOKEN Permissions
Backend	Set up job	2026-12-12T15:46:21.2421031Z Contents: read
Backend	Set up job	2026-12-12T15:46:21.2421654Z Metadata: read
Backend	Set up job	2026-12-12T15:46:21.2422724Z ##[endgroup]
Backend	Set up job	2026-12-12T15:46:21.2424931Z Secret source: Actions
Backend	Set up job	2026-12-12T15:46:21.2426045Z Cache mode: write
Backend	Set up job	2026-12-12T15:46:21.2426764Z Prepare workflow directory
Backend	Set up job	2026-12-12T15:46:21.2971147Z Prepare all required actions
Backend	Set up job	2026-12-12T15:46:21.3044416Z Getting action download info
Backend	Set up job	2026-12-12T15:46:21.7287875Z Download action repository 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
Backend	Set up job	2026-12-12T15:46:21.9969830Z Complete job name: Backend
Backend	Initialize containers	﻿2026-12-12T15:46:22.0648879Z ##[group]Checking docker version
Backend	Initialize containers	2026-12-12T15:46:22.0662636Z ##[command]/usr/bin/docker version --format '{{.Server.APIVersion}}'
Backend	Initialize containers	2026-12-12T15:46:22.1563286Z '1.48'
Backend	Initialize containers	2026-12-12T15:46:22.1579973Z Docker daemon API version: '1.48'
Backend	Initialize containers	2026-12-12T15:46:22.1580808Z ##[command]/usr/bin/docker version --format '{{.Client.APIVersion}}'
Backend	Initialize containers	2026-12-12T15:46:22.1783123Z '1.48'
Backend	Initialize containers	2026-12-12T15:46:22.1802004Z Docker client API version: '1.48'
Backend	Initialize containers	2026-12-12T15:46:22.1808497Z ##[endgroup]
Backend	Initialize containers	2026-12-12T15:46:22.1811628Z ##[group]Clean up resources from previous jobs
Backend	Initialize containers	2026-12-12T15:46:22.1817974Z ##[command]/usr/bin/docker ps --all --quiet --no-trunc --filter "label=d90689"
Backend	Initialize containers	2026-12-12T15:46:22.2000356Z ##[command]/usr/bin/docker network prune --force --filter "label=d90689"
Backend	Initialize containers	2026-12-12T15:46:22.2182252Z ##[endgroup]
Backend	Initialize containers	2026-12-12T15:46:22.2183140Z ##[group]Create local container network
Backend	Initialize containers	2026-12-12T15:46:22.2193685Z ##[command]/usr/bin/docker network create --label d90689 github_network_285085919607442dbdb145fcbf0c9a3b
Backend	Initialize containers	2026-12-12T15:46:22.2790271Z 36fd8f0f9c864ab49956a93eb191a3bc109de16c72020e6612408e571feb82ae
Backend	Initialize containers	2026-12-12T15:46:22.2818916Z ##[endgroup]
Backend	Initialize containers	2026-12-12T15:46:22.2847345Z ##[group]Starting job container
Backend	Initialize containers	2026-12-12T15:46:22.2872368Z ##[command]/usr/bin/docker pull python:3.15.2-slim@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e
Backend	Initialize containers	2026-12-12T15:46:22.9653771Z docker.io/library/python@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e: Pulling from library/python
Backend	Initialize containers	2026-12-12T15:46:23.2481943Z 40748add9f4f: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:23.2483725Z f27677aa9900: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:23.2485150Z 56ea9ca2dc43: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:23.2486458Z 95e91f534ac4: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:23.2487427Z 95e91f534ac4: Waiting
Backend	Initialize containers	2026-12-12T15:46:23.4750866Z f27677aa9900: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:23.4754531Z f27677aa9900: Download complete
Backend	Initialize containers	2026-12-12T15:46:23.5084945Z 56ea9ca2dc43: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:23.5087039Z 56ea9ca2dc43: Download complete
Backend	Initialize containers	2026-12-12T15:46:23.5577720Z 40748add9f4f: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:23.5578679Z 40748add9f4f: Download complete
Backend	Initialize containers	2026-12-12T15:46:23.6900398Z 95e91f534ac4: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:23.6901454Z 95e91f534ac4: Download complete
Backend	Initialize containers	2026-12-12T15:46:24.5753507Z 40748add9f4f: Pull complete
Backend	Initialize containers	2026-12-12T15:46:24.8410898Z f27677aa9900: Pull complete
Backend	Initialize containers	2026-12-12T15:46:25.5343390Z 56ea9ca2dc43: Pull complete
Backend	Initialize containers	2026-12-12T15:46:25.5442907Z 95e91f534ac4: Pull complete
Backend	Initialize containers	2026-12-12T15:46:25.5514702Z Digest: sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e
Backend	Initialize containers	2026-12-12T15:46:25.5530179Z Status: Downloaded newer image for python@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e
Backend	Initialize containers	2026-12-12T15:46:25.5541991Z docker.io/library/python:3.15.2-slim@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e
Backend	Initialize containers	2026-12-12T15:46:25.5634124Z ##[command]/usr/bin/docker create --name 122a146caa4c47b18c9473811b0aac4b_python3152slimsha25608a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e_d77a89 --label d90689 --workdir /__w/verified-agentic-coding-sample/verified-agentic-coding-sample --network github_network_285085919607442dbdb145fcbf0c9a3b  -e "HOME=/github/home" -e GITHUB_ACTIONS=true -e CI=true -v "/var/run/docker.sock":"/var/run/docker.sock" -v "/home/runner/work":"/__w" -v "/home/runner/actions-runner/cached/2.338.2/externals":"/__e":ro -v "/home/runner/work/_temp":"/__w/_temp" -v "/home/runner/work/_actions":"/__w/_actions" -v "/opt/hostedtoolcache":"/__t" -v "/home/runner/work/_temp/_github_home":"/github/home" -v "/home/runner/work/_temp/_github_workflow":"/github/workflow" --entrypoint "tail" python:3.15.2-slim@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e "-f" "/dev/null"
Backend	Initialize containers	2026-12-12T15:46:25.6006903Z bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Initialize containers	2026-12-12T15:46:25.6037351Z ##[command]/usr/bin/docker start bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Initialize containers	2026-12-12T15:46:25.8050483Z bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Initialize containers	2026-12-12T15:46:25.8075184Z ##[command]/usr/bin/docker ps --all --filter id=bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890 --filter status=running --no-trunc --format "{{.ID}} {{.Status}}"
Backend	Initialize containers	2026-12-12T15:46:25.8229754Z bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890 Up Less than a second
Backend	Initialize containers	2026-12-12T15:46:25.8254279Z ##[command]/usr/bin/docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Initialize containers	2026-12-12T15:46:25.8412343Z HOME=/github/home
Backend	Initialize containers	2026-12-12T15:46:25.8412819Z GITHUB_ACTIONS=true
Backend	Initialize containers	2026-12-12T15:46:25.8413127Z CI=true
Backend	Initialize containers	2026-12-12T15:46:25.8413508Z PATH=/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
Backend	Initialize containers	2026-12-12T15:46:25.8413942Z LANG=C.UTF-8
Backend	Initialize containers	2026-12-12T15:46:25.8414166Z PYTHON_VERSION=3.15.2
Backend	Initialize containers	2026-12-12T15:46:25.8414932Z PYTHON_SHA256=8b5536d280142ecf6cdfe15d12a21ba1c65e300bbf7b28a8d0cdb849575797de
Backend	Initialize containers	2026-12-12T15:46:25.8438192Z ##[endgroup]
Backend	Initialize containers	2026-12-12T15:46:25.8439902Z ##[group]Starting postgres service container
Backend	Initialize containers	2026-12-12T15:46:25.8441315Z ##[command]/usr/bin/docker pull postgres:19.0-bookworm@sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241
Backend	Initialize containers	2026-12-12T15:46:26.6385168Z docker.io/library/postgres@sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241: Pulling from library/postgres
Backend	Initialize containers	2026-12-12T15:46:26.9192461Z b1dd3d113aab: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9193394Z 9ddf5beff0bf: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9194013Z c0585f06d24e: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9194404Z a01503864114: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9194811Z a4c27d3bc57f: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9195253Z 24de5ba0ed09: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9195702Z c7899997a43f: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9196119Z 3d0638a3b7f4: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9196552Z 739d8cc9464a: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9196977Z bc70851773ac: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9197451Z 1315b78e1f1a: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9197904Z 7998d1bd6f1f: Pulling fs layer
Backend	Initialize containers	2026-12-12T15:46:26.9198683Z c7899997a43f: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9199054Z 3d0638a3b7f4: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9199401Z 739d8cc9464a: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9199747Z bc70851773ac: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9200159Z 1315b78e1f1a: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9212660Z a01503864114: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9213306Z 7998d1bd6f1f: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9213675Z a4c27d3bc57f: Waiting
Backend	Initialize containers	2026-12-12T15:46:26.9214002Z 24de5ba0ed09: Waiting
Backend	Initialize containers	2026-12-12T15:46:27.1423570Z 9ddf5beff0bf: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.1508917Z c0585f06d24e: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.1510211Z c0585f06d24e: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.2379228Z b1dd3d113aab: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.3700808Z a01503864114: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.3932106Z a4c27d3bc57f: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.3932885Z a4c27d3bc57f: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.4678299Z 24de5ba0ed09: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.5917239Z 24de5ba0ed09: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.5917812Z c7899997a43f: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.5918440Z c7899997a43f: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.6173989Z 3d0638a3b7f4: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.6174739Z 3d0638a3b7f4: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.8075900Z bc70851773ac: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.8076519Z bc70851773ac: Download complete
Backend	Initialize containers	2026-12-12T15:46:27.8432228Z 1315b78e1f1a: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:27.8432852Z 1315b78e1f1a: Download complete
Backend	Initialize containers	2026-12-12T15:46:28.0317389Z 7998d1bd6f1f: Verifying Checksum
Backend	Initialize containers	2026-12-12T15:46:28.0318147Z 7998d1bd6f1f: Download complete
Backend	Initialize containers	2026-12-12T15:46:28.0983104Z 739d8cc9464a: Download complete
Backend	Initialize containers	2026-12-12T15:46:28.4504463Z b1dd3d113aab: Pull complete
Backend	Initialize containers	2026-12-12T15:46:28.7474736Z 9ddf5beff0bf: Pull complete
Backend	Initialize containers	2026-12-12T15:46:28.8791267Z c0585f06d24e: Pull complete
Backend	Initialize containers	2026-12-12T15:46:28.9163628Z a01503864114: Pull complete
Backend	Initialize containers	2026-12-12T15:46:29.2350194Z a4c27d3bc57f: Pull complete
Backend	Initialize containers	2026-12-12T15:46:29.2992561Z 24de5ba0ed09: Pull complete
Backend	Initialize containers	2026-12-12T15:46:29.3071935Z c7899997a43f: Pull complete
Backend	Initialize containers	2026-12-12T15:46:29.3162342Z 3d0638a3b7f4: Pull complete
Backend	Initialize containers	2026-12-12T15:46:32.7479343Z 739d8cc9464a: Pull complete
Backend	Initialize containers	2026-12-12T15:46:32.7670372Z bc70851773ac: Pull complete
Backend	Initialize containers	2026-12-12T15:46:32.7784939Z 1315b78e1f1a: Pull complete
Backend	Initialize containers	2026-12-12T15:46:32.7917152Z 7998d1bd6f1f: Pull complete
Backend	Initialize containers	2026-12-12T15:46:32.7966725Z Digest: sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241
Backend	Initialize containers	2026-12-12T15:46:32.7980898Z Status: Downloaded newer image for postgres@sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241
Backend	Initialize containers	2026-12-12T15:46:32.7988769Z docker.io/library/postgres:19.0-bookworm@sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241
Backend	Initialize containers	2026-12-12T15:46:32.8037927Z ##[command]/usr/bin/docker create --name 15b72c07960948eb97c16dde5f62a362_postgres190bookwormsha256f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241_140210 --label d90689 --network github_network_285085919607442dbdb145fcbf0c9a3b --network-alias postgres --health-cmd "pg_isready -h 127.0.0.1 -U starter -d starter" --health-interval 2s --health-timeout 3s --health-retries 15 -e "POSTGRES_DB=starter" -e "POSTGRES_USER=starter" -e "POSTGRES_PASSWORD=starter-ci" -e GITHUB_ACTIONS=true -e CI=true postgres:19.0-bookworm@sha256:f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241
Backend	Initialize containers	2026-12-12T15:46:32.8320149Z 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:32.8340368Z ##[command]/usr/bin/docker start 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:32.9733067Z 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:32.9754290Z ##[command]/usr/bin/docker ps --all --filter id=4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68 --filter status=running --no-trunc --format "{{.ID}} {{.Status}}"
Backend	Initialize containers	2026-12-12T15:46:32.9932069Z 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68 Up Less than a second (health: starting)
Backend	Initialize containers	2026-12-12T15:46:32.9959558Z ##[command]/usr/bin/docker port 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:33.0173496Z ##[endgroup]
Backend	Initialize containers	2026-12-12T15:46:33.0187500Z ##[group]Waiting for all services to be ready
Backend	Initialize containers	2026-12-12T15:46:33.0198368Z ##[command]/usr/bin/docker inspect --format="{{if .Config.Healthcheck}}{{print .State.Health.Status}}{{end}}" 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:33.0380275Z starting
Backend	Initialize containers	2026-12-12T15:46:33.0411285Z postgres service is starting, waiting 2 seconds before checking again.
Backend	Initialize containers	2026-12-12T15:46:35.0415934Z ##[command]/usr/bin/docker inspect --format="{{if .Config.Healthcheck}}{{print .State.Health.Status}}{{end}}" 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Initialize containers	2026-12-12T15:46:35.0592801Z healthy
Backend	Initialize containers	2026-12-12T15:46:35.0615045Z postgres service is healthy.
Backend	Initialize containers	2026-12-12T15:46:35.0615984Z ##[endgroup]
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:35.1025476Z ##[group]Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1026199Z with:
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1026457Z   persist-credentials: false
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1026790Z   repository: nashorn74/verified-agentic-coding-sample
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1029298Z   token: ***
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1029510Z   ssh-strict: true
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1029716Z   ssh-user: git
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1029899Z   clean: true
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1030107Z   sparse-checkout-cone-mode: true
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1030371Z   fetch-depth: 1
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1030578Z   fetch-tags: false
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1030782Z   show-progress: true
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1030984Z   lfs: false
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1031165Z   submodules: false
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1031371Z   set-safe-directory: true
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1031610Z   allow-unsafe-pr-checkout: false
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1032253Z env:
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1032467Z   POSTGRES_HOST: postgres
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1032713Z   POSTGRES_DB: starter
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1032925Z   POSTGRES_USER: starter
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1033202Z   POSTGRES_PASSWORD: starter-ci
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1033437Z ##[endgroup]
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.1097957Z ##[command]/usr/bin/docker exec  bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890 sh -c "cat /etc/*release | grep ^ID"
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5099744Z Syncing repository: nashorn74/verified-agentic-coding-sample
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5102592Z ##[group]Getting Git version info
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5103571Z Working directory is '/__w/verified-agentic-coding-sample/verified-agentic-coding-sample'
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5104939Z ##[endgroup]
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5105683Z Deleting the contents of '/__w/verified-agentic-coding-sample/verified-agentic-coding-sample'
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5106727Z The repository will be downloaded using the GitHub REST API
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5107604Z To create a local Git repository instead, add Git 2.18 or higher to the PATH
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:35.5108288Z Downloading the archive
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:36.2402100Z Writing archive to disk
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:36.2415004Z Extracting the archive
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:36.2529166Z [command]/usr/bin/tar xz --warning=no-unknown-keyword --overwrite -C /__w/verified-agentic-coding-sample/verified-agentic-coding-sample/32b5d0bc-6be6-4fa0-8cb3-c95164507005 -f /__w/verified-agentic-coding-sample/verified-agentic-coding-sample/32b5d0bc-6be6-4fa0-8cb3-c95164507005.tar.gz
Backend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:36.2777774Z Resolved version nashorn74-verified-agentic-coding-sample-8909a96
Backend	Install dependencies	﻿2026-12-12T15:46:36.3083988Z ##[group]Run python -m pip install --disable-pip-version-check -r requirements.txt
Backend	Install dependencies	2026-12-12T15:46:36.3084784Z [36;1mpython -m pip install --disable-pip-version-check -r requirements.txt[0m
Backend	Install dependencies	2026-12-12T15:46:36.3088079Z shell: sh -e {0}
Backend	Install dependencies	2026-12-12T15:46:36.3088319Z env:
Backend	Install dependencies	2026-12-12T15:46:36.3088527Z   POSTGRES_HOST: postgres
Backend	Install dependencies	2026-12-12T15:46:36.3088781Z   POSTGRES_DB: starter
Backend	Install dependencies	2026-12-12T15:46:36.3089016Z   POSTGRES_USER: starter
Backend	Install dependencies	2026-12-12T15:46:36.3089256Z   POSTGRES_PASSWORD: starter-ci
Backend	Install dependencies	2026-12-12T15:46:36.3089504Z ##[endgroup]
Backend	Install dependencies	2026-12-12T15:46:37.7672083Z WARNING: The directory '/github/home/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
Backend	Install dependencies	2026-12-12T15:46:37.9153807Z Collecting alembic==1.20.1 (from -r requirements.txt (line 2))
Backend	Install dependencies	2026-12-12T15:46:37.9409855Z   Downloading alembic-1.20.1-py3-none-any.whl.metadata (7.3 kB)
Backend	Install dependencies	2026-12-12T15:46:37.9819721Z Collecting annotated-doc==0.0.7 (from -r requirements.txt (line 3))
Backend	Install dependencies	2026-12-12T15:46:37.9844987Z   Downloading annotated_doc-0.0.7-py3-none-any.whl.metadata (6.4 kB)
Backend	Install dependencies	2026-12-12T15:46:37.9908173Z Collecting annotated-types==0.8.0 (from -r requirements.txt (line 4))
Backend	Install dependencies	2026-12-12T15:46:37.9933657Z   Downloading annotated_types-0.8.0-py3-none-any.whl.metadata (15 kB)
Backend	Install dependencies	2026-12-12T15:46:38.0057874Z Collecting anyio==4.16.0 (from -r requirements.txt (line 5))
Backend	Install dependencies	2026-12-12T15:46:38.0089973Z   Downloading anyio-4.16.0-py3-none-any.whl.metadata (4.7 kB)
Backend	Install dependencies	2026-12-12T15:46:38.0200134Z Collecting click==8.5.1 (from -r requirements.txt (line 6))
Backend	Install dependencies	2026-12-12T15:46:38.0228720Z   Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
Backend	Install dependencies	2026-12-12T15:46:38.0565294Z Collecting fastapi==0.168.0 (from -r requirements.txt (line 7))
Backend	Install dependencies	2026-12-12T15:46:38.0601033Z   Downloading fastapi-0.168.0-py3-none-any.whl.metadata (27 kB)
Backend	Install dependencies	2026-12-12T15:46:38.0756795Z Collecting h11==0.16.0 (from -r requirements.txt (line 8))
Backend	Install dependencies	2026-12-12T15:46:38.0783532Z   Downloading h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
Backend	Install dependencies	2026-12-12T15:46:38.0871347Z Collecting httpcore2==2.18.1 (from -r requirements.txt (line 9))
Backend	Install dependencies	2026-12-12T15:46:38.0898238Z   Downloading httpcore2-2.18.1-py3-none-any.whl.metadata (31 kB)
Backend	Install dependencies	2026-12-12T15:46:38.1004775Z Collecting httpx2==2.18.1 (from -r requirements.txt (line 10))
Backend	Install dependencies	2026-12-12T15:46:38.1031274Z   Downloading httpx2-2.18.1-py3-none-any.whl.metadata (9.7 kB)
Backend	Install dependencies	2026-12-12T15:46:38.1137704Z Collecting idna==3.22 (from -r requirements.txt (line 11))
Backend	Install dependencies	2026-12-12T15:46:38.1166978Z   Downloading idna-3.22-py3-none-any.whl.metadata (7.2 kB)
Backend	Install dependencies	2026-12-12T15:46:38.1236806Z Collecting iniconfig==2.3.1 (from -r requirements.txt (line 12))
Backend	Install dependencies	2026-12-12T15:46:38.1267404Z   Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Backend	Install dependencies	2026-12-12T15:46:38.1366630Z Collecting Mako==1.4.3 (from -r requirements.txt (line 13))
Backend	Install dependencies	2026-12-12T15:46:38.1393976Z   Downloading mako-1.4.3-py3-none-any.whl.metadata (2.9 kB)
Backend	Install dependencies	2026-12-12T15:46:38.1879528Z Collecting MarkupSafe==3.0.4 (from -r requirements.txt (line 14))
Backend	Install dependencies	2026-12-12T15:46:38.1908102Z   Downloading markupsafe-3.0.4-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
Backend	Install dependencies	2026-12-12T15:46:38.2034697Z Collecting opentelemetry-api==1.46.1 (from -r requirements.txt (line 15))
Backend	Install dependencies	2026-12-12T15:46:38.2067639Z   Downloading opentelemetry_api-1.46.1-py3-none-any.whl.metadata (1.5 kB)
Backend	Install dependencies	2026-12-12T15:46:38.2165819Z Collecting packaging==26.4 (from -r requirements.txt (line 16))
Backend	Install dependencies	2026-12-12T15:46:38.2193530Z   Downloading packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
Backend	Install dependencies	2026-12-12T15:46:38.2268441Z Collecting pluggy==1.7.0 (from -r requirements.txt (line 17))
Backend	Install dependencies	2026-12-12T15:46:38.2294084Z   Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Backend	Install dependencies	2026-12-12T15:46:38.3828751Z Collecting psycopg-binary==3.3.10 (from -r requirements.txt (line 18))
Backend	Install dependencies	2026-12-12T15:46:38.3858602Z   Downloading psycopg_binary-3.3.10-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (2.7 kB)
Backend	Install dependencies	2026-12-12T15:46:38.3968559Z Collecting psycopg==3.3.10 (from -r requirements.txt (line 19))
Backend	Install dependencies	2026-12-12T15:46:38.3997556Z   Downloading psycopg-3.3.10-py3-none-any.whl.metadata (4.3 kB)
Backend	Install dependencies	2026-12-12T15:46:38.4924153Z Collecting pydantic==2.14.4 (from -r requirements.txt (line 20))
Backend	Install dependencies	2026-12-12T15:46:38.4953577Z   Downloading pydantic-2.14.4-py3-none-any.whl.metadata (143 kB)
Backend	Install dependencies	2026-12-12T15:46:39.1255218Z Collecting pydantic_core==2.50.5 (from -r requirements.txt (line 21))
Backend	Install dependencies	2026-12-12T15:46:39.1301192Z   Downloading pydantic_core-2.50.5-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (6.6 kB)
Backend	Install dependencies	2026-12-12T15:46:39.1408274Z Collecting Pygments==2.21.0 (from -r requirements.txt (line 22))
Backend	Install dependencies	2026-12-12T15:46:39.1447668Z   Downloading pygments-2.21.0-py3-none-any.whl.metadata (2.5 kB)
Backend	Install dependencies	2026-12-12T15:46:39.1755448Z Collecting pytest==9.2.0 (from -r requirements.txt (line 23))
Backend	Install dependencies	2026-12-12T15:46:39.1785848Z   Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Backend	Install dependencies	2026-12-12T15:46:39.5268893Z Collecting SQLAlchemy==2.1.10 (from -r requirements.txt (line 24))
Backend	Install dependencies	2026-12-12T15:46:39.5308655Z   Downloading sqlalchemy-2.1.10-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (9.7 kB)
Backend	Install dependencies	2026-12-12T15:46:39.5530793Z Collecting starlette==1.10.0 (from -r requirements.txt (line 25))
Backend	Install dependencies	2026-12-12T15:46:39.5559722Z   Downloading starlette-1.10.0-py3-none-any.whl.metadata (6.6 kB)
Backend	Install dependencies	2026-12-12T15:46:39.5645015Z Collecting truststore==0.10.5 (from -r requirements.txt (line 26))
Backend	Install dependencies	2026-12-12T15:46:39.5671669Z   Downloading truststore-0.10.5-py3-none-any.whl.metadata (4.5 kB)
Backend	Install dependencies	2026-12-12T15:46:39.5733050Z Collecting typing-inspection==0.4.5 (from -r requirements.txt (line 27))
Backend	Install dependencies	2026-12-12T15:46:39.5758120Z   Downloading typing_inspection-0.4.5-py3-none-any.whl.metadata (2.6 kB)
Backend	Install dependencies	2026-12-12T15:46:39.5866431Z Collecting typing_extensions==4.16.0 (from -r requirements.txt (line 28))
Backend	Install dependencies	2026-12-12T15:46:39.5893009Z   Downloading typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6058127Z Collecting uvicorn==0.56.0 (from -r requirements.txt (line 29))
Backend	Install dependencies	2026-12-12T15:46:39.6092291Z   Downloading uvicorn-0.56.0-py3-none-any.whl.metadata (6.8 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6424488Z Downloading alembic-1.20.1-py3-none-any.whl (270 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6457740Z Downloading annotated_doc-0.0.7-py3-none-any.whl (5.3 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6483157Z Downloading annotated_types-0.8.0-py3-none-any.whl (13 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6508966Z Downloading anyio-4.16.0-py3-none-any.whl (134 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6539053Z Downloading click-8.5.1-py3-none-any.whl (126 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6570143Z Downloading fastapi-0.168.0-py3-none-any.whl (162 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6599717Z Downloading h11-0.16.0-py3-none-any.whl (37 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6626089Z Downloading httpcore2-2.18.1-py3-none-any.whl (87 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6651132Z Downloading httpx2-2.18.1-py3-none-any.whl (99 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6678347Z Downloading idna-3.22-py3-none-any.whl (70 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6705022Z Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6729683Z Downloading mako-1.4.3-py3-none-any.whl (80 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6761013Z Downloading markupsafe-3.0.4-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6793895Z Downloading opentelemetry_api-1.46.1-py3-none-any.whl (65 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6821909Z Downloading packaging-26.4-py3-none-any.whl (140 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6850308Z Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
Backend	Install dependencies	2026-12-12T15:46:39.6894022Z Downloading psycopg_binary-3.3.10-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (3.9 MB)
Backend	Install dependencies	2026-12-12T15:46:39.7049334Z    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.9/3.9 MB 295.7 MB/s  0:00:00
Backend	Install dependencies	2026-12-12T15:46:39.7078611Z Downloading psycopg-3.3.10-py3-none-any.whl (228 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7109329Z Downloading pydantic-2.14.4-py3-none-any.whl (494 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7182869Z Downloading pydantic_core-2.50.5-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (2.3 MB)
Backend	Install dependencies	2026-12-12T15:46:39.7277920Z    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.3/2.3 MB 289.8 MB/s  0:00:00
Backend	Install dependencies	2026-12-12T15:46:39.7310120Z Downloading pygments-2.21.0-py3-none-any.whl (1.3 MB)
Backend	Install dependencies	2026-12-12T15:46:39.7344598Z    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 660.1 MB/s  0:00:00
Backend	Install dependencies	2026-12-12T15:46:39.7374533Z Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7416182Z Downloading sqlalchemy-2.1.10-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (4.7 MB)
Backend	Install dependencies	2026-12-12T15:46:39.7592788Z    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.7/4.7 MB 288.9 MB/s  0:00:00
Backend	Install dependencies	2026-12-12T15:46:39.7622094Z Downloading starlette-1.10.0-py3-none-any.whl (80 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7647860Z Downloading truststore-0.10.5-py3-none-any.whl (19 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7676296Z Downloading typing_inspection-0.4.5-py3-none-any.whl (14 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7705969Z Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Backend	Install dependencies	2026-12-12T15:46:39.7732360Z Downloading uvicorn-0.56.0-py3-none-any.whl (88 kB)
Backend	Install dependencies	2026-12-12T15:46:39.9824015Z Installing collected packages: typing_extensions, truststore, Pygments, psycopg-binary, psycopg, pluggy, packaging, MarkupSafe, iniconfig, idna, h11, click, annotated-types, annotated-doc, uvicorn, typing-inspection, SQLAlchemy, pytest, pydantic_core, opentelemetry-api, Mako, httpcore2, anyio, starlette, pydantic, httpx2, alembic, fastapi
Backend	Install dependencies	2026-12-12T15:46:44.3741634Z 
Backend	Install dependencies	2026-12-12T15:46:44.3766606Z Successfully installed Mako-1.4.3 MarkupSafe-3.0.4 Pygments-2.21.0 SQLAlchemy-2.1.10 alembic-1.20.1 annotated-doc-0.0.7 annotated-types-0.8.0 anyio-4.16.0 click-8.5.1 fastapi-0.168.0 h11-0.16.0 httpcore2-2.18.1 httpx2-2.18.1 idna-3.22 iniconfig-2.3.1 opentelemetry-api-1.46.1 packaging-26.4 pluggy-1.7.0 psycopg-3.3.10 psycopg-binary-3.3.10 pydantic-2.14.4 pydantic_core-2.50.5 pytest-9.2.0 starlette-1.10.0 truststore-0.10.5 typing-inspection-0.4.5 typing_extensions-4.16.0 uvicorn-0.56.0
Backend	Install dependencies	2026-12-12T15:46:44.3770991Z WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
Backend	Apply migrations	﻿2026-12-12T15:46:44.5529098Z ##[group]Run python -m alembic upgrade head
Backend	Apply migrations	2026-12-12T15:46:44.5529492Z [36;1mpython -m alembic upgrade head[0m
Backend	Apply migrations	2026-12-12T15:46:44.5529859Z shell: sh -e {0}
Backend	Apply migrations	2026-12-12T15:46:44.5530060Z env:
Backend	Apply migrations	2026-12-12T15:46:44.5530261Z   POSTGRES_HOST: postgres
Backend	Apply migrations	2026-12-12T15:46:44.5530508Z   POSTGRES_DB: starter
Backend	Apply migrations	2026-12-12T15:46:44.5530724Z   POSTGRES_USER: starter
Backend	Apply migrations	2026-12-12T15:46:44.5530962Z   POSTGRES_PASSWORD: starter-ci
Backend	Apply migrations	2026-12-12T15:46:44.5531213Z ##[endgroup]
Backend	Run backend suite including booking concurrency	﻿2026-12-12T15:46:45.6528749Z ##[group]Run python -m pytest -vv
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6529127Z [36;1mpython -m pytest -vv[0m
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6529481Z shell: sh -e {0}
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6529700Z env:
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6529904Z   POSTGRES_HOST: postgres
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6530153Z   POSTGRES_DB: starter
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6530386Z   POSTGRES_USER: starter
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6530638Z   POSTGRES_PASSWORD: starter-ci
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:45.6530902Z ##[endgroup]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2242404Z ============================= test session starts ==============================
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2243728Z platform linux -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- /usr/local/bin/python
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2244502Z cachedir: .pytest_cache
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2245282Z rootdir: /__w/verified-agentic-coding-sample/verified-agentic-coding-sample/backend
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2246297Z configfile: pytest.ini
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2246756Z testpaths: tests
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.2247111Z plugins: anyio-4.16.0
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.9454895Z collecting ... collected 22 items
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:46.9455491Z 
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.0592158Z tests/test_booking_001.py::test_booking_001_nested_json_returns_invalid_request[array] PASSED [  4%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.1721984Z tests/test_booking_001.py::test_booking_001_nested_json_returns_invalid_request[object] PASSED [  9%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.2701127Z tests/test_booking_create.py::test_req_01_create_persists_booking_and_lists_it_only_for_the_resource PASSED [ 13%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.3485579Z tests/test_booking_create.py::test_req_02_invalid_ranges_leave_an_empty_resource_unchanged PASSED [ 18%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.4300954Z tests/test_booking_create.py::test_req_02_invalid_ranges_inside_an_existing_booking_take_precedence PASSED [ 22%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.5044971Z tests/test_booking_create.py::test_req_02_range_order_compares_instants_across_offsets PASSED [ 27%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.5988182Z tests/test_booking_create.py::test_req_03_overlapping_bookings_for_one_resource_are_rejected PASSED [ 31%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:47.6725466Z tests/test_booking_create.py::test_req_04_bookings_can_touch_either_end_of_an_existing_booking PASSED [ 36%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:48.6320943Z tests/test_booking_create.py::test_req_05_concurrent_overlapping_pair_has_exactly_one_winner PASSED [ 40%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:49.6043366Z tests/test_booking_create.py::test_req_04_concurrent_touching_pair_persists_both_bookings PASSED [ 45%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.5307624Z tests/test_booking_create.py::test_req_05_concurrent_separate_pair_persists_both_bookings PASSED [ 50%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.5984189Z tests/test_booking_create.py::test_req_06_overlap_has_exact_http_error_and_preserves_original PASSED [ 54%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.6791373Z tests/test_booking_create.py::test_req_07_database_column_types_storage_and_utc_responses PASSED [ 59%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.7521571Z tests/test_booking_create.py::test_req_07_berlin_daylight_saving_transition_compares_instants PASSED [ 63%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.8469217Z tests/test_booking_create.py::test_post_content_type_and_validation_precedence PASSED [ 68%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:50.9372947Z tests/test_booking_create.py::test_post_caller_header_and_missing_resource_errors PASSED [ 72%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.0355152Z tests/test_booking_create.py::test_post_body_shape_precedes_time_validation_and_unknown_fields_are_ignored PASSED [ 77%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.1604309Z tests/test_booking_create.py::test_post_rejects_invalid_time_strings_without_persisting PASSED [ 81%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.2249423Z tests/test_booking_create.py::test_post_wire_range_limits_apply_after_offset_conversion PASSED [ 86%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.2942017Z tests/test_booking_create.py::test_get_resources_empty_and_sorted_by_name_then_id_in_code_point_order PASSED [ 90%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.3813971Z tests/test_booking_create.py::test_get_bookings_ignores_caller_filters_resource_and_sorts_by_start PASSED [ 95%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.5340506Z tests/test_health.py::test_health_checks_postgresql PASSED               [100%]
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.5341033Z 
Backend	Run backend suite including booking concurrency	2026-12-12T15:46:51.5341236Z ============================== 22 passed in 5.19s ==============================
Backend	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:51.8483915Z Post job cleanup.
Backend	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:51.8491471Z ##[command]/usr/bin/docker exec  bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890 sh -c "cat /etc/*release | grep ^ID"
Backend	Stop containers	﻿2026-12-12T15:46:52.0660434Z Stop and remove container: 122a146caa4c47b18c9473811b0aac4b_python3152slimsha25608a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e_d77a89
Backend	Stop containers	2026-12-12T15:46:52.0667692Z ##[command]/usr/bin/docker rm --force bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Stop containers	2026-12-12T15:46:52.6351567Z bba82a15b534ccafed042c9f8e5bc2dc6de9deb58cbec54d25006f2c3130e890
Backend	Stop containers	2026-12-12T15:46:52.6382630Z Print service container logs: 15b72c07960948eb97c16dde5f62a362_postgres190bookwormsha256f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241_140210
Backend	Stop containers	2026-12-12T15:46:52.6388180Z ##[command]/usr/bin/docker logs --details 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Stop containers	2026-12-12T15:46:52.6544145Z  initdb: warning: enabling "trust" authentication for local connections
Backend	Stop containers	2026-12-12T15:46:52.6545167Z  The files belonging to this database system will be owned by user "postgres".
Backend	Stop containers	2026-12-12T15:46:52.6546570Z  initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
Backend	Stop containers	2026-12-12T15:46:52.6548478Z  2026-12-12 15:46:34.010 UTC [1] LOG:  starting PostgreSQL 19.0 (Debian 19.0-2.pgdg12+1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 12.2.0-14+deb12u1) 12.2.0, 64-bit
Backend	Stop containers	2026-12-12T15:46:52.6549848Z  2026-12-12 15:46:34.010 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
Backend	Stop containers	2026-12-12T15:46:52.6550714Z  2026-12-12 15:46:34.010 UTC [1] LOG:  listening on IPv6 address "::", port 5432
Backend	Stop containers	2026-12-12T15:46:52.6552244Z  2026-12-12 15:46:34.011 UTC [1] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
Backend	Stop containers	2026-12-12T15:46:52.6553242Z  2026-12-12 15:46:34.016 UTC [73] LOG:  database system was shut down at 2026-12-12 15:46:33 UTC
Backend	Stop containers	2026-12-12T15:46:52.6554268Z  2026-12-12 15:46:34.020 UTC [1] LOG:  database system is ready to accept connections
Backend	Stop containers	2026-12-12T15:46:52.6555189Z  2026-12-12 15:46:47.558 UTC [150] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6557398Z  2026-12-12 15:46:47.558 UTC [150] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 01:30:00-08","2027-01-15 02:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6560160Z  2026-12-12 15:46:47.558 UTC [150] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6562978Z  2026-12-12 15:46:47.565 UTC [150] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6565240Z  2026-12-12 15:46:47.565 UTC [150] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6567632Z  2026-12-12 15:46:47.565 UTC [150] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6568697Z  2026-12-12 15:46:47.572 UTC [150] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6569981Z  2026-12-12 15:46:47.572 UTC [150] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:15:00-08","2027-01-15 02:45:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6572002Z  2026-12-12 15:46:47.572 UTC [150] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6573455Z  2026-12-12 15:46:47.578 UTC [150] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6574689Z  2026-12-12 15:46:47.578 UTC [150] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 01:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6576189Z  2026-12-12 15:46:47.578 UTC [150] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6577811Z  2026-12-12 15:46:47.584 UTC [150] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6579035Z  2026-12-12 15:46:47.584 UTC [150] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6580519Z  2026-12-12 15:46:47.584 UTC [150] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6581707Z  2026-12-12 15:46:47.738 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6583992Z  2026-12-12 15:46:47.738 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-0, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-0, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6585592Z  2026-12-12 15:46:47.738 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6586603Z  2026-12-12 15:46:47.758 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6587851Z  2026-12-12 15:46:47.758 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-1, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-1, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6589370Z  2026-12-12 15:46:47.758 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6590372Z  2026-12-12 15:46:47.775 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6591617Z  2026-12-12 15:46:47.775 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-2, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-2, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6593338Z  2026-12-12 15:46:47.775 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6594342Z  2026-12-12 15:46:47.793 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6595585Z  2026-12-12 15:46:47.793 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-3, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-3, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6597303Z  2026-12-12 15:46:47.793 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6598293Z  2026-12-12 15:46:47.812 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6599534Z  2026-12-12 15:46:47.812 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-4, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-4, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6601033Z  2026-12-12 15:46:47.812 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6602327Z  2026-12-12 15:46:47.831 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6603602Z  2026-12-12 15:46:47.831 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-5, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-5, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6605273Z  2026-12-12 15:46:47.831 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6606270Z  2026-12-12 15:46:47.849 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6607527Z  2026-12-12 15:46:47.849 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-6, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-6, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6609036Z  2026-12-12 15:46:47.849 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6610032Z  2026-12-12 15:46:47.867 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6611676Z  2026-12-12 15:46:47.867 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-7, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-7, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6613416Z  2026-12-12 15:46:47.867 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6614408Z  2026-12-12 15:46:47.886 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6615654Z  2026-12-12 15:46:47.886 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-8, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-8, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6617155Z  2026-12-12 15:46:47.886 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6618291Z  2026-12-12 15:46:47.904 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6619533Z  2026-12-12 15:46:47.904 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-9, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-9, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6621039Z  2026-12-12 15:46:47.904 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6622257Z  2026-12-12 15:46:47.923 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6623511Z  2026-12-12 15:46:47.923 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-10, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-10, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6625021Z  2026-12-12 15:46:47.923 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6626139Z  2026-12-12 15:46:47.941 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6627386Z  2026-12-12 15:46:47.941 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-11, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-11, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6628898Z  2026-12-12 15:46:47.941 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6629893Z  2026-12-12 15:46:47.957 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6631200Z  2026-12-12 15:46:47.957 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-12, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-12, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6632925Z  2026-12-12 15:46:47.957 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6633943Z  2026-12-12 15:46:47.974 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6635195Z  2026-12-12 15:46:47.974 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-13, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-13, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6636711Z  2026-12-12 15:46:47.974 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6637717Z  2026-12-12 15:46:47.992 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6638969Z  2026-12-12 15:46:47.992 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-14, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-14, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6640619Z  2026-12-12 15:46:47.992 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6641610Z  2026-12-12 15:46:48.010 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6643108Z  2026-12-12 15:46:48.010 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-15, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-15, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6644634Z  2026-12-12 15:46:48.010 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6645622Z  2026-12-12 15:46:48.026 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6646873Z  2026-12-12 15:46:48.026 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-16, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-16, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6648521Z  2026-12-12 15:46:48.026 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6649520Z  2026-12-12 15:46:48.043 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6650780Z  2026-12-12 15:46:48.043 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-17, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-17, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6652542Z  2026-12-12 15:46:48.043 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6653557Z  2026-12-12 15:46:48.060 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6654844Z  2026-12-12 15:46:48.060 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-18, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-18, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6656381Z  2026-12-12 15:46:48.060 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6657384Z  2026-12-12 15:46:48.078 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6658644Z  2026-12-12 15:46:48.078 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-19, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-19, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6660305Z  2026-12-12 15:46:48.078 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6661309Z  2026-12-12 15:46:48.096 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6662778Z  2026-12-12 15:46:48.096 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-20, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-20, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6664307Z  2026-12-12 15:46:48.096 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6665304Z  2026-12-12 15:46:48.112 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6666568Z  2026-12-12 15:46:48.112 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-21, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-21, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6668219Z  2026-12-12 15:46:48.112 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6669212Z  2026-12-12 15:46:48.130 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6670463Z  2026-12-12 15:46:48.130 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-22, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-22, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6672207Z  2026-12-12 15:46:48.130 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6673219Z  2026-12-12 15:46:48.147 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6674479Z  2026-12-12 15:46:48.147 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-23, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-23, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6675986Z  2026-12-12 15:46:48.147 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6676977Z  2026-12-12 15:46:48.164 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6678228Z  2026-12-12 15:46:48.164 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-24, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-24, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6679750Z  2026-12-12 15:46:48.164 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6680761Z  2026-12-12 15:46:48.181 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6682396Z  2026-12-12 15:46:48.181 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-25, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-25, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6683939Z  2026-12-12 15:46:48.181 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6684959Z  2026-12-12 15:46:48.198 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6686214Z  2026-12-12 15:46:48.198 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-26, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-26, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6687732Z  2026-12-12 15:46:48.198 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6688740Z  2026-12-12 15:46:48.216 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6690141Z  2026-12-12 15:46:48.216 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-27, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-27, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6691664Z  2026-12-12 15:46:48.216 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6692849Z  2026-12-12 15:46:48.234 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6694107Z  2026-12-12 15:46:48.234 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-28, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-28, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6695629Z  2026-12-12 15:46:48.234 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6696636Z  2026-12-12 15:46:48.251 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6697896Z  2026-12-12 15:46:48.251 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-29, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-29, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6699407Z  2026-12-12 15:46:48.251 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6700411Z  2026-12-12 15:46:48.271 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6701668Z  2026-12-12 15:46:48.271 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-30, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-30, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6703615Z  2026-12-12 15:46:48.271 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6704648Z  2026-12-12 15:46:48.288 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6705924Z  2026-12-12 15:46:48.288 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-31, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-31, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6707454Z  2026-12-12 15:46:48.288 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6708459Z  2026-12-12 15:46:48.305 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6709713Z  2026-12-12 15:46:48.305 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-32, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-32, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6711353Z  2026-12-12 15:46:48.305 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6712529Z  2026-12-12 15:46:48.323 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6713798Z  2026-12-12 15:46:48.323 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-33, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-33, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6715314Z  2026-12-12 15:46:48.323 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6716316Z  2026-12-12 15:46:48.340 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6717578Z  2026-12-12 15:46:48.340 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-34, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-34, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6719142Z  2026-12-12 15:46:48.340 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6720134Z  2026-12-12 15:46:48.363 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6721469Z  2026-12-12 15:46:48.363 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-35, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-35, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6723202Z  2026-12-12 15:46:48.363 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6724359Z  2026-12-12 15:46:48.381 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6725609Z  2026-12-12 15:46:48.381 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-36, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-36, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6727129Z  2026-12-12 15:46:48.381 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6728125Z  2026-12-12 15:46:48.400 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6729372Z  2026-12-12 15:46:48.400 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-37, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-37, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6730896Z  2026-12-12 15:46:48.400 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6732207Z  2026-12-12 15:46:48.419 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6733461Z  2026-12-12 15:46:48.419 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-38, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-38, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6734993Z  2026-12-12 15:46:48.419 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6735995Z  2026-12-12 15:46:48.437 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6737243Z  2026-12-12 15:46:48.437 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-39, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-39, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6738756Z  2026-12-12 15:46:48.437 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6739750Z  2026-12-12 15:46:48.457 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6740992Z  2026-12-12 15:46:48.457 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-40, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-40, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6742767Z  2026-12-12 15:46:48.457 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6743776Z  2026-12-12 15:46:48.476 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6745027Z  2026-12-12 15:46:48.476 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-41, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-41, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6746744Z  2026-12-12 15:46:48.476 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6747745Z  2026-12-12 15:46:48.495 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6748990Z  2026-12-12 15:46:48.495 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-42, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-42, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6750506Z  2026-12-12 15:46:48.495 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6751499Z  2026-12-12 15:46:48.514 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6752973Z  2026-12-12 15:46:48.514 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-43, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-43, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6754635Z  2026-12-12 15:46:48.514 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6755638Z  2026-12-12 15:46:48.531 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6756887Z  2026-12-12 15:46:48.531 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-44, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-44, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6758411Z  2026-12-12 15:46:48.531 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6759403Z  2026-12-12 15:46:48.547 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6760652Z  2026-12-12 15:46:48.547 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-45, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-45, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6762380Z  2026-12-12 15:46:48.547 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6763374Z  2026-12-12 15:46:48.564 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6764637Z  2026-12-12 15:46:48.564 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-46, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-46, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6766149Z  2026-12-12 15:46:48.564 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6767280Z  2026-12-12 15:46:48.579 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6768527Z  2026-12-12 15:46:48.579 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-47, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-47, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6770056Z  2026-12-12 15:46:48.579 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6771053Z  2026-12-12 15:46:48.597 UTC [154] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6772524Z  2026-12-12 15:46:48.597 UTC [154] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-48, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-48, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6774044Z  2026-12-12 15:46:48.597 UTC [154] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6775194Z  2026-12-12 15:46:48.614 UTC [155] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6776445Z  2026-12-12 15:46:48.614 UTC [155] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-49, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(concurrent-49, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6777960Z  2026-12-12 15:46:48.614 UTC [155] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6778953Z  2026-12-12 15:46:50.587 UTC [171] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6780162Z  2026-12-12 15:46:50.587 UTC [171] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6781631Z  2026-12-12 15:46:50.587 UTC [171] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6782898Z  2026-12-12 15:46:50.664 UTC [173] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6784095Z  2026-12-12 15:46:50.664 UTC [173] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:30:00-08","2027-01-15 03:30:00-08")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-01-15 02:00:00-08","2027-01-15 03:00:00-08")).
Backend	Stop containers	2026-12-12T15:46:52.6785571Z  2026-12-12 15:46:50.664 UTC [173] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6786579Z  2026-12-12 15:46:50.737 UTC [175] ERROR:  conflicting key value violates exclusion constraint "bookings_resource_time_excl"
Backend	Stop containers	2026-12-12T15:46:52.6787931Z  2026-12-12 15:46:50.737 UTC [175] DETAIL:  Key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-03-27 18:00:00-07","2027-03-27 19:00:00-07")) conflicts with existing key (resource_id, tstzrange(start_at, end_at, '[)'::text))=(room-a, ["2027-03-27 17:30:00-07","2027-03-27 18:30:00-07")).
Backend	Stop containers	2026-12-12T15:46:52.6789402Z  2026-12-12 15:46:50.737 UTC [175] STATEMENT:  INSERT INTO bookings (id, resource_id, user_id, start_at, end_at) VALUES ($1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::TIMESTAMP WITH TIME ZONE, $5::TIMESTAMP WITH TIME ZONE)
Backend	Stop containers	2026-12-12T15:46:52.6790209Z  This user must also own the server process.
Backend	Stop containers	2026-12-12T15:46:52.6790480Z  
Backend	Stop containers	2026-12-12T15:46:52.6790746Z  The database cluster will be initialized with locale "en_US.utf8".
Backend	Stop containers	2026-12-12T15:46:52.6791189Z  The default database encoding has accordingly been set to "UTF8".
Backend	Stop containers	2026-12-12T15:46:52.6791602Z  The default text search configuration will be set to "english".
Backend	Stop containers	2026-12-12T15:46:52.6792110Z  
Backend	Stop containers	2026-12-12T15:46:52.6792300Z  Data page checksums are enabled.
Backend	Stop containers	2026-12-12T15:46:52.6792583Z  
Backend	Stop containers	2026-12-12T15:46:52.6792892Z  fixing permissions on existing directory /var/lib/postgresql/19/docker ... ok
Backend	Stop containers	2026-12-12T15:46:52.6793298Z  creating subdirectories ... ok
Backend	Stop containers	2026-12-12T15:46:52.6793604Z  selecting dynamic shared memory implementation ... posix
Backend	Stop containers	2026-12-12T15:46:52.6793952Z  selecting default "max_connections" ... 100
Backend	Stop containers	2026-12-12T15:46:52.6794251Z  selecting default "shared_buffers" ... 128MB
Backend	Stop containers	2026-12-12T15:46:52.6794674Z  selecting default time zone ... Etc/UTC
Backend	Stop containers	2026-12-12T15:46:52.6794943Z  creating configuration files ... ok
Backend	Stop containers	2026-12-12T15:46:52.6795200Z  running bootstrap script ... ok
Backend	Stop containers	2026-12-12T15:46:52.6795483Z  performing post-bootstrap initialization ... ok
Backend	Stop containers	2026-12-12T15:46:52.6795785Z  syncing data to disk ... ok
Backend	Stop containers	2026-12-12T15:46:52.6795999Z  
Backend	Stop containers	2026-12-12T15:46:52.6796157Z  
Backend	Stop containers	2026-12-12T15:46:52.6796374Z  Success. You can now start the database server using:
Backend	Stop containers	2026-12-12T15:46:52.6796662Z  
Backend	Stop containers	2026-12-12T15:46:52.6796920Z      pg_ctl -D /var/lib/postgresql/19/docker -l logfile start
Backend	Stop containers	2026-12-12T15:46:52.6797229Z  
Backend	Stop containers	2026-12-12T15:46:52.6797891Z  waiting for server to start....2026-12-12 15:46:33.678 UTC [53] LOG:  starting PostgreSQL 19.0 (Debian 19.0-2.pgdg12+1) on x86_64-pc-linux-gnu, compiled by gcc (Debian 12.2.0-14+deb12u1) 12.2.0, 64-bit
Backend	Stop containers	2026-12-12T15:46:52.6798794Z  2026-12-12 15:46:33.678 UTC [53] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
Backend	Stop containers	2026-12-12T15:46:52.6799353Z  2026-12-12 15:46:33.683 UTC [58] LOG:  database system was shut down at 2026-12-12 15:46:33 UTC
Backend	Stop containers	2026-12-12T15:46:52.6799871Z  2026-12-12 15:46:33.686 UTC [53] LOG:  database system is ready to accept connections
Backend	Stop containers	2026-12-12T15:46:52.6800237Z   done
Backend	Stop containers	2026-12-12T15:46:52.6800413Z  server started
Backend	Stop containers	2026-12-12T15:46:52.6800606Z  CREATE DATABASE
Backend	Stop containers	2026-12-12T15:46:52.6800784Z  
Backend	Stop containers	2026-12-12T15:46:52.6800938Z  
Backend	Stop containers	2026-12-12T15:46:52.6801239Z  /usr/local/bin/docker-entrypoint.sh: ignoring /docker-entrypoint-initdb.d/*
Backend	Stop containers	2026-12-12T15:46:52.6801627Z  
Backend	Stop containers	2026-12-12T15:46:52.6802171Z  waiting for server to shut down...2026-12-12 15:46:33.878 UTC [53] LOG:  received fast shutdown request
Backend	Stop containers	2026-12-12T15:46:52.6802695Z  .2026-12-12 15:46:33.879 UTC [53] LOG:  aborting any active transactions
Backend	Stop containers	2026-12-12T15:46:52.6803269Z  2026-12-12 15:46:33.881 UTC [53] LOG:  background worker "logical replication launcher" (PID 61) exited with exit code 1
Backend	Stop containers	2026-12-12T15:46:52.6803833Z  2026-12-12 15:46:33.882 UTC [56] LOG:  shutting down
Backend	Stop containers	2026-12-12T15:46:52.6804203Z  2026-12-12 15:46:33.882 UTC [56] LOG:  checkpoint starting: shutdown fast
Backend	Stop containers	2026-12-12T15:46:52.6805420Z  2026-12-12 15:46:33.900 UTC [56] LOG:  checkpoint complete: shutdown fast: wrote 948 buffers (5.8%), wrote 3 SLRU buffers; 0 WAL file(s) added, 0 removed, 0 recycled; write=0.015 s, sync=0.002 s, total=0.018 s; sync files=303, longest=0.001 s, average=0.001 s; distance=4394 kB, estimate=4394 kB; lsn=0/01BA1A78, redo lsn=0/01BA1A78
Backend	Stop containers	2026-12-12T15:46:52.6806587Z  2026-12-12 15:46:33.913 UTC [53] LOG:  database system is shut down
Backend	Stop containers	2026-12-12T15:46:52.6807035Z   done
Backend	Stop containers	2026-12-12T15:46:52.6807204Z  server stopped
Backend	Stop containers	2026-12-12T15:46:52.6807388Z  
Backend	Stop containers	2026-12-12T15:46:52.6807602Z  PostgreSQL init process complete; ready for start up.
Backend	Stop containers	2026-12-12T15:46:52.6807886Z  
Backend	Stop containers	2026-12-12T15:46:52.6813726Z Stop and remove container: 15b72c07960948eb97c16dde5f62a362_postgres190bookwormsha256f8b826440669ad283328d2ac8326682539eddd91867904ad5abf4ec19269d241_140210
Backend	Stop containers	2026-12-12T15:46:52.6815552Z ##[command]/usr/bin/docker rm --force 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Stop containers	2026-12-12T15:46:52.7930604Z 4818388598e1d0d5a08184ef9144534bc0d06d4917861b55cdf98713db2b4c68
Backend	Stop containers	2026-12-12T15:46:52.7966631Z Remove container network: github_network_285085919607442dbdb145fcbf0c9a3b
Backend	Stop containers	2026-12-12T15:46:52.7972113Z ##[command]/usr/bin/docker network rm github_network_285085919607442dbdb145fcbf0c9a3b
Backend	Stop containers	2026-12-12T15:46:52.8903142Z github_network_285085919607442dbdb145fcbf0c9a3b
Backend	Complete job	﻿2026-12-12T15:46:52.8986248Z Cleaning up orphan processes
Decisions record	Set up job	﻿2026-12-12T15:46:21.3218647Z Current runner version: '2.338.2'
Decisions record	Set up job	2026-12-12T15:46:21.3244444Z ##[group]Runner Image Provisioner
Decisions record	Set up job	2026-12-12T15:46:21.3245484Z Hosted Compute Agent
Decisions record	Set up job	2026-12-12T15:46:21.3246076Z Version: 20261111.635
Decisions record	Set up job	2026-12-12T15:46:21.3246677Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Decisions record	Set up job	2026-12-12T15:46:21.3247428Z Build Date: 2026-11-11T01:49:01Z
Decisions record	Set up job	2026-12-12T15:46:21.3248103Z Worker ID: {123d912a-b453-4354-9f66-1492ec43a68e}
Decisions record	Set up job	2026-12-12T15:46:21.3248814Z Region: westus2
Decisions record	Set up job	2026-12-12T15:46:21.3249363Z Cloud: Azure
Decisions record	Set up job	2026-12-12T15:46:21.3249887Z ##[endgroup]
Decisions record	Set up job	2026-12-12T15:46:21.3251857Z ##[group]Operating System
Decisions record	Set up job	2026-12-12T15:46:21.3252512Z Ubuntu
Decisions record	Set up job	2026-12-12T15:46:21.3253032Z 24.04.5
Decisions record	Set up job	2026-12-12T15:46:21.3253537Z LTS
Decisions record	Set up job	2026-12-12T15:46:21.3254030Z ##[endgroup]
Decisions record	Set up job	2026-12-12T15:46:21.3254578Z ##[group]Runner Image
Decisions record	Set up job	2026-12-12T15:46:21.3255155Z Image: ubuntu-24.04
Decisions record	Set up job	2026-12-12T15:46:21.3255706Z Version: 20261129.29.1
Decisions record	Set up job	2026-12-12T15:46:21.3256884Z Included Software: https://github.com/actions/runner-images/blob/ubuntu24/20261129.29/images/ubuntu/Ubuntu2404-Readme.md
Decisions record	Set up job	2026-12-12T15:46:21.3258614Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu24%2F20261129.29
Decisions record	Set up job	2026-12-12T15:46:21.3259563Z ##[endgroup]
Decisions record	Set up job	2026-12-12T15:46:21.3260905Z ##[group]GITHUB_TOKEN Permissions
Decisions record	Set up job	2026-12-12T15:46:21.3263072Z Contents: read
Decisions record	Set up job	2026-12-12T15:46:21.3263612Z Metadata: read
Decisions record	Set up job	2026-12-12T15:46:21.3264191Z ##[endgroup]
Decisions record	Set up job	2026-12-12T15:46:21.3266286Z Secret source: Actions
Decisions record	Set up job	2026-12-12T15:46:21.3267166Z Cache mode: write
Decisions record	Set up job	2026-12-12T15:46:21.3267827Z Prepare workflow directory
Decisions record	Set up job	2026-12-12T15:46:21.3585844Z Prepare all required actions
Decisions record	Set up job	2026-12-12T15:46:21.3667527Z Getting action download info
Decisions record	Set up job	2026-12-12T15:46:21.8269636Z Download action repository 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
Decisions record	Set up job	2026-12-12T15:46:22.0577746Z Complete job name: Decisions record
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:22.1362703Z ##[group]Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1363753Z with:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1364269Z   fetch-depth: 0
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1364827Z   persist-credentials: false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1365577Z   repository: nashorn74/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1369462Z   token: ***
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1369983Z   ssh-strict: true
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1370710Z   ssh-user: git
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1371373Z   clean: true
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1371913Z   sparse-checkout-cone-mode: true
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1372504Z   fetch-tags: false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1373057Z   show-progress: true
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1373576Z   lfs: false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1374078Z   submodules: false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1374599Z   set-safe-directory: true
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1375159Z   allow-unsafe-pr-checkout: false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.1376016Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.3913707Z Syncing repository: nashorn74/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.3916723Z ##[group]Getting Git version info
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.3918361Z Working directory is '/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample'
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.3920153Z [command]/usr/bin/git version
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.3980084Z git version 2.56.1
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4009465Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4037086Z Temporarily overriding HOME='/home/runner/work/_temp/96848f99-c417-4c31-907a-4b14c2f26f2d' before making global git config changes
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4039895Z Adding repository directory to the temporary git global config as a safe directory
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4045501Z [command]/usr/bin/git config --global --add safe.directory /home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4108654Z Deleting the contents of '/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample'
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4115017Z ##[group]Determining repository object format
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4116925Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4118314Z ##[group]Initializing the repository
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4121652Z [command]/usr/bin/git init /home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4246609Z hint: Using 'master' as the name for the initial branch. This default branch name
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4248576Z hint: will change to "main" in Git 3.0. To configure the initial branch name
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4251664Z hint: to use in all of your new repositories, which will suppress this warning,
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4253207Z hint: call:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4254051Z hint:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4255009Z hint: 	git config --global init.defaultBranch <name>
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4256280Z hint:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4259334Z hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4261101Z hint: 'development'. The just-created branch can be renamed via this command:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4262352Z hint:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4263251Z hint: 	git branch -m <name>
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4264236Z hint:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4265476Z hint: Disable this message with "git config set advice.defaultBranchName false"
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4268289Z Initialized empty Git repository in /home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git/
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4272037Z [command]/usr/bin/git remote add origin https://github.com/nashorn74/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4339620Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4341589Z ##[group]Disabling automatic garbage collection
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4344808Z [command]/usr/bin/git config --local gc.auto 0
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4391665Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4393098Z ##[group]Setting up auth
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4394141Z Removing SSH command configuration
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4401838Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4434555Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4930210Z Removing HTTP extra header
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4938497Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.4979312Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5169238Z Removing includeIf entries pointing to credentials config files
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5174213Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5207209Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5410202Z [command]/usr/bin/git config --file /home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config http.https://github.com/.extraheader AUTHORIZATION: basic ***
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5451437Z [command]/usr/bin/git config --local includeIf.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git.path /home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5485296Z [command]/usr/bin/git config --local includeIf.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git/worktrees/*.path /home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5519274Z [command]/usr/bin/git config --local includeIf.gitdir:/github/workspace/.git.path /github/runner_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5555755Z [command]/usr/bin/git config --local includeIf.gitdir:/github/workspace/.git/worktrees/*.path /github/runner_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5588827Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5589843Z ##[group]Fetching the repository
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:22.5595981Z [command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules origin +refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/* +8909a960af5748b3c728771a600e0afa51b2a051:refs/remotes/pull/3/merge
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0306694Z From https://github.com/nashorn74/verified-agentic-coding-sample
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0308664Z  * [new branch]      chore/starter                            -> origin/chore/starter
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0310372Z  * [new branch]      feature/booking-create                   -> origin/feature/booking-create
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0312086Z  * [new branch]      main                                     -> origin/main
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0313405Z  * [new branch]      spec/booking-create                      -> origin/spec/booking-create
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0314418Z  * [new tag]         ch04-spec-ready                          -> ch04-spec-ready
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0315457Z  * [new tag]         ch04-start                               -> ch04-start
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0316698Z  * [new tag]         starter-v1                               -> starter-v1
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0318100Z  * [new ref]         8909a960af5748b3c728771a600e0afa51b2a051 -> pull/3/merge
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0321032Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0322476Z ##[group]Determining the checkout info
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0323994Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0324856Z [command]/usr/bin/git sparse-checkout disable
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0380585Z [command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0412258Z ##[group]Checking out the ref
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0416569Z [command]/usr/bin/git checkout --progress --force refs/remotes/pull/3/merge
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0564279Z Note: switching to 'refs/remotes/pull/3/merge'.
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0565345Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0566110Z You are in 'detached HEAD' state. You can look around, make experimental
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0567686Z changes and commit them, and you can discard any commits you make in this
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0569422Z state without impacting any branches by switching back to a branch.
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0570394Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0571138Z If you want to create a new branch to retain commits you create, you may
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0572229Z do so (now or later) by using -c with the switch command. Example:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0573022Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0573415Z   git switch -c <new-branch-name>
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0573986Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0574279Z Or undo this operation with:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0574828Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0575206Z   git switch -
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0575631Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0576301Z Turn off this advice by setting config variable advice.detachedHead to false
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0577015Z 
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0577881Z HEAD is now at 8909a96 Merge 63cc5a1c458dde238a354e88e4cd2ccf1c93cb67 into 601f67727044878a92dcefc676903dfcf24077e3
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0580772Z ##[endgroup]
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0619754Z [command]/usr/bin/git log -1 --format=%H
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0646665Z 8909a960af5748b3c728771a600e0afa51b2a051
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0653870Z ##[group]Removing auth
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0654816Z Removing SSH command configuration
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0657652Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0688793Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0882633Z Removing HTTP extra header
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0884963Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.0915795Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1110850Z Removing includeIf entries pointing to credentials config files
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1113945Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1144885Z includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1147100Z includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git/worktrees/*.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1148868Z includeif.gitdir:/github/workspace/.git.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1150153Z includeif.gitdir:/github/workspace/.git/worktrees/*.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1155528Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1180768Z /home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1218351Z [command]/usr/bin/git config --local --unset includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git.path \/home\/runner\/work\/_temp\/git\-credentials\-641385b5\-b7f6\-4f57\-8dd4\-b397696e9e06\.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1244520Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git/worktrees/*.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1280025Z /home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1289870Z [command]/usr/bin/git config --local --unset includeif.gitdir:/home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample/.git/worktrees/*.path \/home\/runner\/work\/_temp\/git\-credentials\-641385b5\-b7f6\-4f57\-8dd4\-b397696e9e06\.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1334332Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/github/workspace/.git.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1355242Z /github/runner_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1363621Z [command]/usr/bin/git config --local --unset includeif.gitdir:/github/workspace/.git.path \/github\/runner_temp\/git\-credentials\-641385b5\-b7f6\-4f57\-8dd4\-b397696e9e06\.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1406164Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/github/workspace/.git/worktrees/*.path
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1431210Z /github/runner_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1437624Z [command]/usr/bin/git config --local --unset includeif.gitdir:/github/workspace/.git/worktrees/*.path \/github\/runner_temp\/git\-credentials\-641385b5\-b7f6\-4f57\-8dd4\-b397696e9e06\.config
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1472286Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1656504Z Removing credentials config '/home/runner/work/_temp/git-credentials-641385b5-b7f6-4f57-8dd4-b397696e9e06.config'
Decisions record	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.1666431Z ##[endgroup]
Decisions record	Require decisions for application changes	﻿2026-12-12T15:46:23.1931586Z ##[group]Run app_changed=false
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1933174Z [36;1mapp_changed=false[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1934383Z [36;1mdecisions_changed=false[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1936491Z [36;1mgit diff --name-status --no-renames -z "$BASE_SHA...$HEAD_SHA" > "$RUNNER_TEMP/pr-changes"[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1938898Z [36;1mwhile IFS= read -r -d '' status && IFS= read -r -d '' path; do[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1940745Z [36;1m  case "$path" in[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1942128Z [36;1m    backend/*|frontend/*) app_changed=true ;;[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1943667Z [36;1m    reviews/*/decisions.md)[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1945043Z [36;1m      if [[ "$status" == A || "$status" == M ]]; then[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1946613Z [36;1m        decisions_changed=true[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1947845Z [36;1m      fi[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1948843Z [36;1m      ;;[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1949804Z [36;1m  esac[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1950921Z [36;1mdone < "$RUNNER_TEMP/pr-changes"[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1952230Z [36;1m[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1954135Z [36;1m# A changed record shows that a decision record was written. It cannot verify the decisions are right.[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1956959Z [36;1mif [[ "$app_changed" == true && "$decisions_changed" == false ]]; then[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1959909Z [36;1m  echo '::error::Changes under backend/ or frontend/ require an added or modified reviews/<unit>/decisions.md in this pull request.'[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1962511Z [36;1m  exit 1[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1963467Z [36;1mfi[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.1964570Z [36;1mecho 'Pull request decisions check passed.'[0m
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2001205Z shell: /usr/bin/bash --noprofile --norc -e -o pipefail {0}
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2002823Z env:
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2003876Z   BASE_SHA: 601f67727044878a92dcefc676903dfcf24077e3
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2005430Z   HEAD_SHA: 63cc5a1c458dde238a354e88e4cd2ccf1c93cb67
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2006833Z ##[endgroup]
Decisions record	Require decisions for application changes	2026-12-12T15:46:23.2122523Z Pull request decisions check passed.
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:23.2442557Z Post job cleanup.
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3351156Z [command]/usr/bin/git version
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3395802Z git version 2.56.1
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3437467Z Temporarily overriding HOME='/home/runner/work/_temp/a5df2d76-e471-46df-ad67-dd28b0fa5058' before making global git config changes
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3441335Z Adding repository directory to the temporary git global config as a safe directory
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3444730Z [command]/usr/bin/git config --global --add safe.directory /home/runner/work/verified-agentic-coding-sample/verified-agentic-coding-sample
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3483162Z Removing SSH command configuration
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3488662Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3526875Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3755242Z Removing HTTP extra header
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3761507Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.3814043Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.4011832Z Removing includeIf entries pointing to credentials config files
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.4016328Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
Decisions record	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:23.4049806Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Decisions record	Complete job	﻿2026-12-12T15:46:23.4455510Z Cleaning up orphan processes
Frontend	Set up job	﻿2026-12-12T15:46:20.2440880Z Current runner version: '2.338.2'
Frontend	Set up job	2026-12-12T15:46:20.2462753Z ##[group]Runner Image Provisioner
Frontend	Set up job	2026-12-12T15:46:20.2463337Z Hosted Compute Agent
Frontend	Set up job	2026-12-12T15:46:20.2463744Z Version: 20261111.635
Frontend	Set up job	2026-12-12T15:46:20.2464214Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Frontend	Set up job	2026-12-12T15:46:20.2464725Z Build Date: 2026-11-11T01:49:01Z
Frontend	Set up job	2026-12-12T15:46:20.2465470Z Worker ID: {e0351949-3daa-434c-85b6-c497f9dbf820}
Frontend	Set up job	2026-12-12T15:46:20.2465926Z Region: eastus2
Frontend	Set up job	2026-12-12T15:46:20.2466286Z Cloud: Azure
Frontend	Set up job	2026-12-12T15:46:20.2466692Z ##[endgroup]
Frontend	Set up job	2026-12-12T15:46:20.2467846Z ##[group]Operating System
Frontend	Set up job	2026-12-12T15:46:20.2468287Z Ubuntu
Frontend	Set up job	2026-12-12T15:46:20.2468656Z 24.04.5
Frontend	Set up job	2026-12-12T15:46:20.2469002Z LTS
Frontend	Set up job	2026-12-12T15:46:20.2469383Z ##[endgroup]
Frontend	Set up job	2026-12-12T15:46:20.2469782Z ##[group]Runner Image
Frontend	Set up job	2026-12-12T15:46:20.2470272Z Image: ubuntu-24.04
Frontend	Set up job	2026-12-12T15:46:20.2470665Z Version: 20261129.29.1
Frontend	Set up job	2026-12-12T15:46:20.2471322Z Included Software: https://github.com/actions/runner-images/blob/ubuntu24/20261129.29/images/ubuntu/Ubuntu2404-Readme.md
Frontend	Set up job	2026-12-12T15:46:20.2472464Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu24%2F20261129.29
Frontend	Set up job	2026-12-12T15:46:20.2473114Z ##[endgroup]
Frontend	Set up job	2026-12-12T15:46:20.2473830Z ##[group]GITHUB_TOKEN Permissions
Frontend	Set up job	2026-12-12T15:46:20.2475570Z Contents: read
Frontend	Set up job	2026-12-12T15:46:20.2476014Z Metadata: read
Frontend	Set up job	2026-12-12T15:46:20.2476381Z ##[endgroup]
Frontend	Set up job	2026-12-12T15:46:20.2478032Z Secret source: Actions
Frontend	Set up job	2026-12-12T15:46:20.2478658Z Cache mode: write
Frontend	Set up job	2026-12-12T15:46:20.2479443Z Prepare workflow directory
Frontend	Set up job	2026-12-12T15:46:20.2884402Z Prepare all required actions
Frontend	Set up job	2026-12-12T15:46:20.2953539Z Getting action download info
Frontend	Set up job	2026-12-12T15:46:20.5646433Z Download action repository 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
Frontend	Set up job	2026-12-12T15:46:20.7583907Z Complete job name: Frontend
Frontend	Initialize containers	﻿2026-12-12T15:46:20.7993027Z ##[group]Checking docker version
Frontend	Initialize containers	2026-12-12T15:46:20.8002321Z ##[command]/usr/bin/docker version --format '{{.Server.APIVersion}}'
Frontend	Initialize containers	2026-12-12T15:46:20.8635434Z '1.48'
Frontend	Initialize containers	2026-12-12T15:46:20.8657900Z Docker daemon API version: '1.48'
Frontend	Initialize containers	2026-12-12T15:46:20.8658390Z ##[command]/usr/bin/docker version --format '{{.Client.APIVersion}}'
Frontend	Initialize containers	2026-12-12T15:46:20.8810647Z '1.48'
Frontend	Initialize containers	2026-12-12T15:46:20.8826526Z Docker client API version: '1.48'
Frontend	Initialize containers	2026-12-12T15:46:20.8831896Z ##[endgroup]
Frontend	Initialize containers	2026-12-12T15:46:20.8833386Z ##[group]Clean up resources from previous jobs
Frontend	Initialize containers	2026-12-12T15:46:20.8837853Z ##[command]/usr/bin/docker ps --all --quiet --no-trunc --filter "label=8ef179"
Frontend	Initialize containers	2026-12-12T15:46:20.8973722Z ##[command]/usr/bin/docker network prune --force --filter "label=8ef179"
Frontend	Initialize containers	2026-12-12T15:46:20.9098524Z ##[endgroup]
Frontend	Initialize containers	2026-12-12T15:46:20.9098887Z ##[group]Create local container network
Frontend	Initialize containers	2026-12-12T15:46:20.9106733Z ##[command]/usr/bin/docker network create --label 8ef179 github_network_dfdbcba376ba4791b67a702fd9a832f3
Frontend	Initialize containers	2026-12-12T15:46:20.9613682Z 8c7f13880657ed5707a03a64a6e0986eb56e84cf6647ab6263172bfa8bb99d67
Frontend	Initialize containers	2026-12-12T15:46:20.9632894Z ##[endgroup]
Frontend	Initialize containers	2026-12-12T15:46:20.9652585Z ##[group]Starting job container
Frontend	Initialize containers	2026-12-12T15:46:20.9668904Z ##[command]/usr/bin/docker pull node:26.15.0-bookworm-slim@sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f
Frontend	Initialize containers	2026-12-12T15:46:21.2080075Z docker.io/library/node@sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f: Pulling from library/node
Frontend	Initialize containers	2026-12-12T15:46:21.2939459Z b1dd3d113aab: Pulling fs layer
Frontend	Initialize containers	2026-12-12T15:46:21.2940350Z fe05ece79d63: Pulling fs layer
Frontend	Initialize containers	2026-12-12T15:46:21.2940858Z 61ca04568e0f: Pulling fs layer
Frontend	Initialize containers	2026-12-12T15:46:21.2941340Z 88dac99988f0: Pulling fs layer
Frontend	Initialize containers	2026-12-12T15:46:21.2941811Z 88dac99988f0: Waiting
Frontend	Initialize containers	2026-12-12T15:46:21.3747985Z fe05ece79d63: Verifying Checksum
Frontend	Initialize containers	2026-12-12T15:46:21.3748818Z fe05ece79d63: Download complete
Frontend	Initialize containers	2026-12-12T15:46:21.4311940Z 88dac99988f0: Download complete
Frontend	Initialize containers	2026-12-12T15:46:21.4694432Z b1dd3d113aab: Verifying Checksum
Frontend	Initialize containers	2026-12-12T15:46:21.4695556Z b1dd3d113aab: Download complete
Frontend	Initialize containers	2026-12-12T15:46:21.6268780Z 61ca04568e0f: Verifying Checksum
Frontend	Initialize containers	2026-12-12T15:46:21.6274162Z 61ca04568e0f: Download complete
Frontend	Initialize containers	2026-12-12T15:46:22.2205418Z b1dd3d113aab: Pull complete
Frontend	Initialize containers	2026-12-12T15:46:24.3446884Z fe05ece79d63: Pull complete
Frontend	Initialize containers	2026-12-12T15:46:26.2738196Z 61ca04568e0f: Pull complete
Frontend	Initialize containers	2026-12-12T15:46:26.2818386Z 88dac99988f0: Pull complete
Frontend	Initialize containers	2026-12-12T15:46:26.2858644Z Digest: sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f
Frontend	Initialize containers	2026-12-12T15:46:26.2864697Z Status: Downloaded newer image for node@sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f
Frontend	Initialize containers	2026-12-12T15:46:26.2872135Z docker.io/library/node:26.15.0-bookworm-slim@sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f
Frontend	Initialize containers	2026-12-12T15:46:26.2948523Z ##[command]/usr/bin/docker create --name 0df704377f2f47efb506ad7e12f10795_node26150bookwormslimsha2564a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f_078cae --label 8ef179 --workdir /__w/verified-agentic-coding-sample/verified-agentic-coding-sample --network github_network_dfdbcba376ba4791b67a702fd9a832f3  -e "HOME=/github/home" -e GITHUB_ACTIONS=true -e CI=true -v "/var/run/docker.sock":"/var/run/docker.sock" -v "/home/runner/work":"/__w" -v "/home/runner/actions-runner/cached/2.338.2/externals":"/__e":ro -v "/home/runner/work/_temp":"/__w/_temp" -v "/home/runner/work/_actions":"/__w/_actions" -v "/opt/hostedtoolcache":"/__t" -v "/home/runner/work/_temp/_github_home":"/github/home" -v "/home/runner/work/_temp/_github_workflow":"/github/workflow" --entrypoint "tail" node:26.15.0-bookworm-slim@sha256:4a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f "-f" "/dev/null"
Frontend	Initialize containers	2026-12-12T15:46:26.3202784Z 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Initialize containers	2026-12-12T15:46:26.3228381Z ##[command]/usr/bin/docker start 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Initialize containers	2026-12-12T15:46:26.4879405Z 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Initialize containers	2026-12-12T15:46:26.4904031Z ##[command]/usr/bin/docker ps --all --filter id=7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec --filter status=running --no-trunc --format "{{.ID}} {{.Status}}"
Frontend	Initialize containers	2026-12-12T15:46:26.5016717Z 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec Up Less than a second
Frontend	Initialize containers	2026-12-12T15:46:26.5038950Z ##[command]/usr/bin/docker inspect --format "{{range .Config.Env}}{{println .}}{{end}}" 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Initialize containers	2026-12-12T15:46:26.5175635Z HOME=/github/home
Frontend	Initialize containers	2026-12-12T15:46:26.5185830Z GITHUB_ACTIONS=true
Frontend	Initialize containers	2026-12-12T15:46:26.5186121Z CI=true
Frontend	Initialize containers	2026-12-12T15:46:26.5186558Z PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
Frontend	Initialize containers	2026-12-12T15:46:26.5186969Z NODE_VERSION=26.15.0
Frontend	Initialize containers	2026-12-12T15:46:26.5199077Z ##[endgroup]
Frontend	Initialize containers	2026-12-12T15:46:26.5206865Z ##[group]Waiting for all services to be ready
Frontend	Initialize containers	2026-12-12T15:46:26.5208454Z ##[endgroup]
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:26.5415582Z ##[group]Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5416057Z with:
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5416228Z   persist-credentials: false
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5416469Z   repository: nashorn74/verified-agentic-coding-sample
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418070Z   token: ***
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418222Z   ssh-strict: true
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418381Z   ssh-user: git
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418532Z   clean: true
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418693Z   sparse-checkout-cone-mode: true
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5418877Z   fetch-depth: 1
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419024Z   fetch-tags: false
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419178Z   show-progress: true
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419332Z   lfs: false
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419477Z   submodules: false
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419633Z   set-safe-directory: true
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5419810Z   allow-unsafe-pr-checkout: false
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5420071Z ##[endgroup]
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.5463485Z ##[command]/usr/bin/docker exec  7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec sh -c "cat /etc/*release | grep ^ID"
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8190550Z Syncing repository: nashorn74/verified-agentic-coding-sample
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8192005Z ##[group]Getting Git version info
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8192998Z Working directory is '/__w/verified-agentic-coding-sample/verified-agentic-coding-sample'
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8193777Z ##[endgroup]
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8194139Z Deleting the contents of '/__w/verified-agentic-coding-sample/verified-agentic-coding-sample'
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8194604Z The repository will be downloaded using the GitHub REST API
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8194877Z To create a local Git repository instead, add Git 2.18 or higher to the PATH
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:26.8195315Z Downloading the archive
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:27.2027355Z Writing archive to disk
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:27.2097543Z Extracting the archive
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:27.2180616Z [command]/usr/bin/tar xz --warning=no-unknown-keyword --overwrite -C /__w/verified-agentic-coding-sample/verified-agentic-coding-sample/947da333-2172-4c40-9547-a1a4b3519528 -f /__w/verified-agentic-coding-sample/verified-agentic-coding-sample/947da333-2172-4c40-9547-a1a4b3519528.tar.gz
Frontend	Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:27.2361489Z Resolved version nashorn74-verified-agentic-coding-sample-8909a96
Frontend	Install dependencies	﻿2026-12-12T15:46:27.2676257Z ##[group]Run npm ci --no-audit --no-fund
Frontend	Install dependencies	2026-12-12T15:46:27.2676572Z [36;1mnpm ci --no-audit --no-fund[0m
Frontend	Install dependencies	2026-12-12T15:46:27.2679024Z shell: sh -e {0}
Frontend	Install dependencies	2026-12-12T15:46:27.2679166Z ##[endgroup]
Frontend	Install dependencies	2026-12-12T15:46:28.8199153Z 
Frontend	Install dependencies	2026-12-12T15:46:28.8199884Z added 88 packages in 1s
Frontend	Type-check	﻿2026-12-12T15:46:28.8872249Z ##[group]Run npm exec -- tsc --noEmit
Frontend	Type-check	2026-12-12T15:46:28.8872494Z [36;1mnpm exec -- tsc --noEmit[0m
Frontend	Type-check	2026-12-12T15:46:28.8872750Z shell: sh -e {0}
Frontend	Type-check	2026-12-12T15:46:28.8872881Z ##[endgroup]
Frontend	Run Vitest	﻿2026-12-12T15:46:29.3660257Z ##[group]Run npm test
Frontend	Run Vitest	2026-12-12T15:46:29.3660468Z [36;1mnpm test[0m
Frontend	Run Vitest	2026-12-12T15:46:29.3660692Z shell: sh -e {0}
Frontend	Run Vitest	2026-12-12T15:46:29.3660816Z ##[endgroup]
Frontend	Run Vitest	2026-12-12T15:46:29.4896850Z 
Frontend	Run Vitest	2026-12-12T15:46:29.4897548Z > test
Frontend	Run Vitest	2026-12-12T15:46:29.4900804Z > vitest run
Frontend	Run Vitest	2026-12-12T15:46:29.4900955Z 
Frontend	Run Vitest	2026-12-12T15:46:29.7336819Z 
Frontend	Run Vitest	2026-12-12T15:46:29.7339369Z [1m[30m[46m RUN [49m[39m[22m [36mv5.1.2 [39m[90m/__w/verified-agentic-coding-sample/verified-agentic-coding-sample/frontend[39m
Frontend	Run Vitest	2026-12-12T15:46:29.7340758Z 
Frontend	Run Vitest	2026-12-12T15:46:30.7015830Z  [32m✓[39m src/App.test.tsx [2m([22m[2m18 tests[22m[2m)[22m[33m 400[2mms[22m[39m
Frontend	Run Vitest	2026-12-12T15:46:30.7066572Z 
Frontend	Run Vitest	2026-12-12T15:46:30.7067692Z [2m Test Files [22m [1m[32m1 passed[39m[22m[90m (1)[39m
Frontend	Run Vitest	2026-12-12T15:46:30.7068420Z [2m      Tests [22m [1m[32m18 passed[39m[22m[90m (18)[39m
Frontend	Run Vitest	2026-12-12T15:46:30.7068805Z [2m   Start at [22m 15:46:29
Frontend	Run Vitest	2026-12-12T15:46:30.7069249Z [2m   Duration [22m 964ms[2m (tests 46%, environment 38%, import 8%, transform 8%)[22m
Frontend	Run Vitest	2026-12-12T15:46:30.7095578Z 
Frontend	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	﻿2026-12-12T15:46:30.7584848Z Post job cleanup.
Frontend	Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1	2026-12-12T15:46:30.7592350Z ##[command]/usr/bin/docker exec  7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec sh -c "cat /etc/*release | grep ^ID"
Frontend	Stop containers	﻿2026-12-12T15:46:30.9288850Z Stop and remove container: 0df704377f2f47efb506ad7e12f10795_node26150bookwormslimsha2564a5807762790d6e489c993634938788d597859e636be4c5219f4f3690119ba2f_078cae
Frontend	Stop containers	2026-12-12T15:46:30.9292223Z ##[command]/usr/bin/docker rm --force 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Stop containers	2026-12-12T15:46:31.0379799Z 7a0ac5eabbc0ebe2c4e8ded70d99aea930e494c4c9a5fbcafb538f5401f10eec
Frontend	Stop containers	2026-12-12T15:46:31.0410781Z Remove container network: github_network_dfdbcba376ba4791b67a702fd9a832f3
Frontend	Stop containers	2026-12-12T15:46:31.0413638Z ##[command]/usr/bin/docker network rm github_network_dfdbcba376ba4791b67a702fd9a832f3
Frontend	Stop containers	2026-12-12T15:46:31.1113170Z github_network_dfdbcba376ba4791b67a702fd9a832f3
Frontend	Complete job	﻿2026-12-12T15:46:31.1178109Z Cleaning up orphan processes
```
