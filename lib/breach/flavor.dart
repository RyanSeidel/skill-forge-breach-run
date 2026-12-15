import 'package:material_ui/material_ui.dart';

import 'package:forge_ui/forge_ui.dart';

/// Names and icons that change with the theme (plan section 10).
class RunFlavor {
  const RunFlavor({
    required this.story,
    required this.roomWord,
    required this.lifeName,
    required this.lifeIcon,
    required this.currency,
    required this.currencyIcon,
    required this.merchant,
    required this.merchantLine,
    required this.floorNames,
    required this.bossLine,
  });

  final String story;
  final String roomWord;
  final String lifeName;
  final IconData lifeIcon;
  final String currency;
  final IconData currencyIcon;
  final String merchant;
  final String merchantLine;
  final List<String> floorNames;
  final String bossLine;

  static RunFlavor of(GameTheme t) => switch (t.id) {
        'terminal' => const RunFlavor(
            story: 'Each room is a locked system. Crack it, collect bits, stay connected.',
            roomWord: 'SYSTEM',
            lifeName: 'Connection',
            lifeIcon: Icons.wifi_rounded,
            currency: 'BITS',
            currencyIcon: Icons.memory_rounded,
            merchant: 'BLACK MARKET',
            merchantLine: '> connection established. browse the goods. no refunds.',
            floorNames: ['PERIMETER', 'INTERNAL NETWORK', 'ROOT'],
            bossLine: '> root shell detected. final lock engaged.',
          ),
        'forest' => const RunFlavor(
            story: 'Dig down through the cave. Every chamber you clear drops gems.',
            roomWord: 'CHAMBER',
            lifeName: 'Hearts',
            lifeIcon: Icons.favorite_rounded,
            currency: 'GEMS',
            currencyIcon: Icons.diamond_rounded,
            merchant: 'TRAVELLING TRADER',
            merchantLine: "Rest a moment, traveller. These might help you below.",
            floorNames: ['MOSSY CAVERN', 'CRYSTAL DEPTHS', 'LAVA HOLLOW'],
            bossLine: 'Something large stirs at the bottom of the cave…',
          ),
        _ => const RunFlavor(
            story: 'Break through the corporate mainframe one firewall at a time.',
            roomWord: 'FIREWALL',
            lifeName: 'Shields',
            lifeIcon: Icons.shield_rounded,
            currency: 'CREDITS',
            currencyIcon: Icons.toll_rounded,
            merchant: 'DATA BROKER',
            merchantLine: 'Need an edge, runner? Everything has a price.',
            floorNames: ['OUTER FIREWALL', 'CORE SYSTEMS', 'MAINFRAME'],
            bossLine: 'MAINFRAME DEFENSE ONLINE. FINAL BREACH.',
          ),
      };
}
