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

  /// The run's story and names. Forest (a cave crawl) is the only theme now;
  /// switch on [t.id] here again if more themes come back.
  static RunFlavor of(GameTheme t) => const RunFlavor(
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
      );
}
