# This app's part of the flauk build: $(this) is its name, make $(this) lists its targets.

# jniLibs are gitignored, so every Android build cross-compiles the bridge first.
$(this).prebuild := gobridge/build-android.sh
$(this).targets  += install-linux uninstall-linux

.PHONY: $(this)-install-linux $(this)-uninstall-linux

# Menu entry and icon; PREFIX defaults to ~/.local.
$(this)-install-linux: $(this)-linux
	$($(this).dir)/linux/install.sh

$(this)-uninstall-linux:
	$($(this).dir)/linux/install.sh --uninstall
