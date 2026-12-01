{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  inputs.flake-utils.url = "github:numtide/flake-utils";

  outputs = {
    self,
    nixpkgs,
    flake-utils,
  }:
    flake-utils.lib.eachDefaultSystem (
      system: let
        pkgs = nixpkgs.legacyPackages.${system};
        python = pkgs.python3;
        pythonPackages = python.withPackages (ps:
          with ps; [
            fpdf2
          ]);
      in {
        devShells.default = pkgs.mkShell {
          buildInputs = [pythonPackages];
        };
        packages.default = pythonPackages;
      }
    );
}
