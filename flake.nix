{
  description = "Advent of Code 2026";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAll = f: nixpkgs.lib.genAttrs systems (s: f nixpkgs.legacyPackages.${s});
    in
    {
      devShells = forAll (pkgs: {
        default = pkgs.mkShell {
          packages = with pkgs; [
            python313
            uv
          ];
          env = {
            # use nix python, never download one
            UV_PYTHON = "${pkgs.python313}/bin/python";
            UV_PYTHON_DOWNLOADS = "never";
            # manylinux wheels (shapely etc.) need libstdc++/libz at runtime
            LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
              pkgs.stdenv.cc.cc.lib
              pkgs.zlib
            ];
          };

          shellHook = ''
            uv sync --quiet
            source .venv/bin/activate
          '';
        };
      });
    };
}
