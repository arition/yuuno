#!/usr/bin/env bash

runBuild() {
    pushd $1
    if [ -d lib ]; then
      rm -rf lib
    fi
    if [ -f tsconfig.tsbuildinfo ]; then
      rm tsconfig.tsbuildinfo
    fi
    yarn run build
    popd
}

# Lerna bootstrap was removed in newer Lerna versions and is unnecessary when
# using Yarn workspaces. A plain install at the workspace root is enough.
yarn install --frozen-lockfile

pushd packages
runBuild widgets
runBuild jupyterlab
runBuild notebook
popd

# Notebook nbextensions expect the entrypoint at <dest>/index.js, but the
# webpack build outputs to yuuno-platform/index.js. Provide a copy for modern
# nbclassic validation/runtime.
if [ -f "yuuno_ipython/static/extension/yuuno-platform/index.js" ]; then
  cp -f "yuuno_ipython/static/extension/yuuno-platform/index.js" "yuuno_ipython/static/extension/index.js"
fi
if [ -f "yuuno_ipython/static/extension/yuuno-platform/index.js.LICENSE.txt" ]; then
  cp -f "yuuno_ipython/static/extension/yuuno-platform/index.js.LICENSE.txt" "yuuno_ipython/static/extension/index.js.LICENSE.txt"
fi

if [ "$1" == "dev" ]; then
  jupyter labextension develop --overwrite .

  # Notebook 7 removed `jupyter nbextension`; use nbclassic's compatible CLI.
  if jupyter nbclassic-extension --help >/dev/null 2>&1; then
    jupyter nbclassic-extension install yuuno_ipython --sys-prefix --py --symlink
    jupyter nbclassic-extension enable yuuno_ipython --sys-prefix --py
  else
    jupyter nbextension install yuuno_ipython --sys-prefix --py --symlink
    jupyter nbextension enable yuuno_ipython --sys-prefix --py
  fi
fi
