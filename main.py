import defines
import argparse
import configurator


def init_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog = "Fina",description="FINA - A simple example application.")
    
    parser.add_argument("--version", "-v", action="version", 
                        version=f"%(prog)s: v{defines.FINA_VERSION_NUMBER} ({defines.FINA_VERSION_NAME})",)
    
    parser.add_argument("--config", "-c", action="store_true", help="Start Configuration Wizard")
    
    return parser


def main():
    parser = init_argparse()
    args = parser.parse_args()

    if args.config:
        configurator.configure_api()
    
    
if __name__ == "__main__":
    main()