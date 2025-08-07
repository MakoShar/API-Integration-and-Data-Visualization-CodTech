"""
Weather Dashboard Launcher
Choose between basic or advanced weather visualization dashboards
"""

import subprocess
import sys
import os

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print a nice banner"""
    print("🌤️" + "="*60 + "🌤️")
    print("     WEATHER DATA VISUALIZATION DASHBOARD LAUNCHER")
    print("🌤️" + "="*60 + "🌤️")
    print()

def print_menu():
    """Print the menu options"""
    print("📊 Available Dashboards:")
    print()
    print("1️⃣  Basic Weather Dashboard")
    print("   • Single city analysis (London)")
    print("   • 4 visualization panels")
    print("   • Temperature, humidity, pressure trends")
    print("   • Statistical analysis")
    print()
    print("2️⃣  Advanced Multi-City Dashboard")
    print("   • 5 cities comparison (London, Paris, NYC, Tokyo, Sydney)")
    print("   • 9 comprehensive visualization panels")
    print("   • Comparative analysis and correlations")
    print("   • Advanced statistical insights")
    print()
    print("3️⃣  Exit")
    print()

def run_dashboard(script_name):
    """Run the specified dashboard script"""
    try:
        print(f"🚀 Launching {script_name}...")
        print("=" * 50)
        result = subprocess.run([sys.executable, script_name], check=True)
        print("\n✅ Dashboard completed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running dashboard: {e}")
    except FileNotFoundError:
        print(f"\n❌ Script not found: {script_name}")
    except KeyboardInterrupt:
        print(f"\n⏹️  Dashboard interrupted by user")

def main():
    """Main launcher function"""
    while True:
        clear_screen()
        print_banner()
        print_menu()
        
        try:
            choice = input("🎯 Select dashboard (1-3): ").strip()
            
            if choice == '1':
                clear_screen()
                print("🌤️  BASIC WEATHER DASHBOARD")
                print("=" * 40)
                run_dashboard('main.py')
                input("\n📱 Press Enter to return to menu...")
                
            elif choice == '2':
                clear_screen()
                print("🌍  ADVANCED MULTI-CITY DASHBOARD")
                print("=" * 45)
                run_dashboard('advanced_dashboard.py')
                input("\n📱 Press Enter to return to menu...")
                
            elif choice == '3':
                clear_screen()
                print("👋 Thank you for using Weather Dashboard!")
                print("🌤️  Stay informed about the weather! 🌤️")
                break
                
            else:
                input("\n❌ Invalid choice. Press Enter to try again...")
                
        except KeyboardInterrupt:
            clear_screen()
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            input(f"\n❌ Unexpected error: {e}\nPress Enter to continue...")

if __name__ == "__main__":
    main()
