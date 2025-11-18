import discord
from discord import app_commands
from discord.ui import View, Select, Button
from discord.ext import commands

# ================================
# ROLE DATA WITH EMOJIS
# ================================
# ================================
# ROLE DATA WITH EMOJIS
# ================================
ROLE_DATA = {
    "🎮 Games": {
        "🖥️ PC Games": {
            "⚡ League of Legends": 1343501337501110325,
            "🔫 Counter Strike 2": 1343501337501110323,
            "⚔️ Dota 2": 1343501337501110324,
            "🎯 Valorant": 1343501337501110318,
            "🚗 GTA Roleplay": 1343501337501110322,
            "🔒 Lockdown Protocol": 1343501337501110321,
            "⭐ Triple A": 1343501337501110320,
            "🏆 PUBG": 1343501337501110319
        },
        "📱 Mobile Games": {
            "👑 Mobile Legend": 1343501337517883456,
            "♛ Honor of Kings": 1343501337517883453,
            "🔫 PUBGM": 1343501337517883455,
            "🔥 Free Fire": 1343501337517883454,
            "🛵 Ojol The Game": 1343501337517883452
        },
        "🎮 Console Games": {
            "🎮 Console Games": 1343501337572409439
        },
        "🔄 Cross-Platform Games": {
            "🔫 Apex Legends": 1343501337501110317,
            "🦸 Marvel Rivals": 1343560179882655764,
            "🐾 Party Animals": 1343560238241943592,
            "🌍 Genshin Impact": 1343501337484071012,
            "🌊 Wuthering Waves": 1343501337484071011,
            "🤪 Stumble Guys": 1343501337484071010,
            "⛏️ Minecraft": 1343501337484071009,
            "🧱 Roblox": 1343501337484071008,
            "🎮 Simulator": 1343501337484071007,
            "👻 Horror": 1343501337484071006,
            "🏎️ Racing": 1343501337484071005,
            "🎨 Indie": 1343501337484071004
        }
    },

    "🎨 Misc": {
        "🎭 Hobbies": {
            "📚 Belajar": 1343501337534402643,
            "🏆 Collectibles": 1343501337534402648,
            "👘 Cosplay": 1343501337534402642,
            "🎬 Film & Series": 1343501337534402646,
            "💻 Gaming Setup": 1343501337559695454,
            "🌟 Idol": 1343501337517883460,
            "📖 Membaca": 1343501337534402647,
            "😂 Meme": 1343501337534402649,
            "🎵 Music": 1343501337534402645,
            "🚗 Otomotif": 1343501337559695452,
            "⚽ Olahraga": 1343501337534402641,
            "💖 Percintaan & Mental Health": 1343501337517883461,
            "🐾 Pet Lovers": 1343501337559695453,
            "🏎️ Racing": 1343501337484071005,
            "🎨 Seni": 1343501337534402644,
            "👗 Fashion": 1343501337572409442,
            "💆 Self-Care": 1343501337559695455
        },

        "🌟 Interests": {
            "💻 Technology": None,
            "🔬 Science": None,
            "🎨 Art & Illustration": None,
            "✍️ Writing": None,
            "🚀 Startups": None,
            "🧠 Psychology": None,
            "💰 Finance": None,
            "💻 Coding": None,
            "🎨 UI/UX": None,
            "🇯🇵 Anime": None,
            "🇰🇷 K-POP": None,
            "✈️ Travel": None,
            "👨‍🍳 Cooking": None,
            "📸 Photography": None
        }
    },

    "🌍 Languages": {
        "🇮🇩 Indonesia": 1411376095151783946,
        "🇬🇧 English": 1438483754459860992
    }
}
# ================================
# UTILITY
# ================================
async def create_or_get_role(guild: discord.Guild, role_name: str):
    role = discord.utils.get(guild.roles, name=role_name)
    if not role:
        role = await guild.create_role(name=role_name)
    return role

def get_role_id(role_name: str):
    """Get role ID from ROLE_DATA by role name"""
    for category_name, category_data in ROLE_DATA.items():
        if isinstance(category_data, dict):
            # Check if it's a nested structure (Games, Hobbies)
            for subcategory_name, subcategory_data in category_data.items():
                if isinstance(subcategory_data, dict):
                    # Subcategory with multiple roles
                    if role_name in subcategory_data:
                        return subcategory_data[role_name]
                else:
                    # Single role in subcategory (like Console Games)
                    if role_name == subcategory_name:
                        return subcategory_data
        else:
            # Direct role mapping (like Languages)
            if role_name in category_data:
                return category_data[role_name]
    return None

def get_all_roles_in_category(category_name):
    """Get all role names in a category"""
    roles = []
    category_data = ROLE_DATA[category_name]
    
    if isinstance(category_data, dict):
        for subcategory_name, subcategory_data in category_data.items():
            if isinstance(subcategory_data, dict):
                roles.extend(subcategory_data.keys())
            else:
                roles.append(subcategory_name)
    else:
        roles.extend(category_data.keys())
    
    return roles

def get_all_roles_in_subcategory(category_name, subcategory_name):
    """Get all role names in a subcategory"""
    category_data = ROLE_DATA[category_name]
    subcategory_data = category_data[subcategory_name]
    
    if isinstance(subcategory_data, dict):
        return list(subcategory_data.keys())
    else:
        return [subcategory_name]

# ================================
# ROLE SELECT VIEW
# ================================
class RoleSelectView(View):
    def __init__(self, guild, member, roles, category_name, subcategory_name=None):
        super().__init__(timeout=300)
        self.guild = guild
        self.member = member
        self.roles_list = roles
        self.category_name = category_name
        self.subcategory_name = subcategory_name

        self.selected_roles = set(role.name for role in member.roles)
        self.confirm_mode = False

        self.add_items()

    def add_items(self):
        self.clear_items()

        # Select menu
        options = []
        for role_name in self.roles_list:
            role_id = get_role_id(role_name)
            
            option = discord.SelectOption(
                label=role_name,
                value=str(role_id) if role_id else role_name,
                default=(role_name in self.selected_roles)
            )
            options.append(option)

        select = Select(
            placeholder="🎯 Pick your roles (multiple selection)",
            min_values=0,
            max_values=len(self.roles_list),
            options=options
        )
        select.callback = self.select_callback
        self.add_item(select)

        # Back button - di row terakhir
        back_btn = Button(label="⬅️ Back", style=discord.ButtonStyle.secondary, row=4)
        back_btn.callback = self.back_callback
        self.add_item(back_btn)

        # Dynamic Done or Confirm button - di row terakhir
        if not self.confirm_mode:
            done_btn = Button(label="✅ Done", style=discord.ButtonStyle.primary, row=4)
            done_btn.callback = self.done_callback
            self.add_item(done_btn)
        else:
            confirm_btn = Button(label="🔒 Confirm", style=discord.ButtonStyle.success, row=4)
            confirm_btn.callback = self.confirm_callback
            self.add_item(confirm_btn)

    async def select_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.member.id:
            await interaction.response.send_message("❌ This menu is not for you!", ephemeral=True)
            return

        selected_values = set(interaction.data["values"])
        
        # Update selected roles set
        self.selected_roles = selected_values
        
        # Update user roles
        for role_name in self.roles_list:
            role_id = get_role_id(role_name)
            if not role_id:
                continue
                
            role_obj = discord.utils.get(interaction.guild.roles, id=role_id)
            if not role_obj:
                continue

            if str(role_id) in selected_values and role_obj not in self.member.roles:
                await self.member.add_roles(role_obj)
            elif str(role_id) not in selected_values and role_obj in self.member.roles:
                await self.member.remove_roles(role_obj)

        # Update the select menu to show new selections
        self.add_items()
        await interaction.response.edit_message(view=self)

    async def done_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.member.id:
            await interaction.response.send_message("❌ This menu is not for you!", ephemeral=True)
            return

        self.confirm_mode = True
        self.add_items()

        await interaction.response.edit_message(
            embed=discord.Embed(
                title="🔒 Confirm Selection",
                description="Click **🔒 Confirm** to finalize your role choices.",
                color=0x00ff00
            ),
            view=self
        )

    async def confirm_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.member.id:
            await interaction.response.send_message("❌ This menu is not for you!", ephemeral=True)
            return

        # Final confirmation - kembali ke menu utama
        view = CategoryView()
        embed = discord.Embed(
            title="🎯 Role Menu - Categories",
            description="✅ Your roles have been updated!\nSelect another category:",
            color=0x00ff00
        )
        await interaction.response.edit_message(embed=embed, view=view)

    async def back_callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.member.id:
            await interaction.response.send_message("❌ This menu is not for you!", ephemeral=True)
            return

        if self.subcategory_name:
            # Back to subcategory view
            category_data = ROLE_DATA[self.category_name]
            
            # Create subcategories list for display
            subcategories_list = "\n".join([f"• {subcat}" for subcat in category_data.keys()])
            
            view = SubcategoryView(self.category_name, category_data)
            embed = discord.Embed(
                title=f"🎯 Role Menu - {self.category_name}", 
                description=f"**Available Subcategories:**\n{subcategories_list}\n\nSelect a subcategory:"
            )
        else:
            # Back to category view
            view = CategoryView()
            embed = discord.Embed(
                title="🎯 Role Menu - Categories", 
                description="Select a category:"
            )
        
        await interaction.response.edit_message(embed=embed, view=view)

# ================================
# SUBCATEGORY VIEW
# ================================
class SubcategoryView(View):
    def __init__(self, category_name, subcategories):
        super().__init__(timeout=300)
        self.category_name = category_name
        self.subcategories = subcategories

        # 5 buttons per row
        subcat_list = list(subcategories.keys())
        for i, subcat in enumerate(subcat_list):
            row = i // 5  # 5 buttons per row
            btn = Button(
                label=subcat, 
                style=discord.ButtonStyle.secondary, 
                custom_id=subcat,
                row=row
            )
            btn.callback = self.subcategory_callback
            self.add_item(btn)

        # Back button di row terakhir
        back_btn = Button(label="⬅️ Back", style=discord.ButtonStyle.secondary, row=row + 1)
        back_btn.callback = self.back_callback
        self.add_item(back_btn)

    async def subcategory_callback(self, interaction: discord.Interaction):
        subcat_name = interaction.data["custom_id"]
        subcat_data = self.subcategories[subcat_name]
        
        # Handle different data structures
        if isinstance(subcat_data, dict):
            roles = list(subcat_data.keys())
        else:
            # For single role subcategories like "Console Games"
            roles = [subcat_name]

        # Create role list display for this subcategory
        role_list_display = "\n".join([f"• {role}" for role in roles])
        
        view = RoleSelectView(interaction.guild, interaction.user, roles, self.category_name, subcat_name)
        embed = discord.Embed(
            title=f"🎯 Role Menu - {self.category_name} > {subcat_name}",
            description=f"**Available Roles:**\n{role_list_display}\n\n**Select your roles below:**👇"
        )
        await interaction.response.edit_message(embed=embed, view=view)

    async def back_callback(self, interaction: discord.Interaction):
        view = CategoryView()
        
        # Create categories list for display
        categories_list = "\n".join([f"• {category}" for category in ROLE_DATA.keys()])
        
        embed = discord.Embed(
            title="🎯 Role Menu - Categories", 
            description=f"**Available Categories:**\n{categories_list}\n\nSelect a category:"
        )
        await interaction.response.edit_message(embed=embed, view=view)

# ================================
# CATEGORY VIEW
# ================================
class CategoryView(View):
    def __init__(self):
        super().__init__(timeout=300)
        categories = list(ROLE_DATA.keys())
        
        for i, category in enumerate(categories):
            btn = Button(
                label=category, 
                style=discord.ButtonStyle.primary, 
                custom_id=category,
                row=i//3  # 3 buttons per row untuk kategori (karena hanya 3 kategori)
            )
            btn.callback = self.category_callback
            self.add_item(btn)

    async def category_callback(self, interaction: discord.Interaction):
        category_name = interaction.data["custom_id"]
        data = ROLE_DATA[category_name]

        # Check if this category should go directly to role selection (Languages)
        if category_name == "Languages":
            # Direct to role selection for Languages
            roles = list(data.keys())
            
            # Create role list display for Languages
            role_list_display = "\n".join([f"• {role}" for role in roles])
            
            view = RoleSelectView(interaction.guild, interaction.user, roles, category_name)
            embed = discord.Embed(
                title=f"🎯 Role Menu - {category_name}", 
                description=f"**Available Roles:**\n{role_list_display}\n\n**Select your roles below:**👇"
            )
        elif isinstance(data, dict):
            # Go to subcategory view for Games and Hobbies
            
            # Create subcategories list for display
            subcategories_list = "\n".join([f"• {subcat}" for subcat in data.keys()])
            
            view = SubcategoryView(category_name, data)
            embed = discord.Embed(
                title=f"🎯 Role Menu - {category_name}", 
                description=f"**Available Subcategories:**\n{subcategories_list}\n\nSelect a subcategory:"
            )
        else:
            # Direct to role selection for other categories (if any)
            roles = list(data.keys())
            
            # Create role list display
            role_list_display = "\n".join([f"• {role}" for role in roles])
            
            view = RoleSelectView(interaction.guild, interaction.user, roles, category_name)
            embed = discord.Embed(
                title=f"🎯 Role Menu - {category_name}", 
                description=f"**Available Roles:**\n{role_list_display}\n\n**Select your roles below:**👇"
            )

        await interaction.response.edit_message(embed=embed, view=view)

# ================================
# SLASH COMMANDS
# ================================
class ReactionRoles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="setup_roles", description="Create all roles defined in the role system")
    @app_commands.default_permissions(administrator=True)
    async def setup_roles(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        
        created_roles = []
        for category_name, category_data in ROLE_DATA.items():
            if isinstance(category_data, dict):
                # Categories with subcategories (Games, Hobbies)
                for subcategory_name, subcategory_data in category_data.items():
                    if isinstance(subcategory_data, dict):
                        # Subcategory with multiple roles
                        for role_name in subcategory_data.keys():
                            role = await create_or_get_role(interaction.guild, role_name)
                            created_roles.append(role_name)
                    else:
                        # Single role subcategory (like Console Games)
                        role = await create_or_get_role(interaction.guild, subcategory_name)
                        created_roles.append(subcategory_name)
            else:
                # Categories without subcategories (Languages)
                for role_name in category_data.keys():
                    role = await create_or_get_role(interaction.guild, role_name)
                    created_roles.append(role_name)
        
        embed = discord.Embed(
            title="✅ Roles Setup Complete",
            description=f"Created/verified {len(created_roles)} roles:\n" + "\n".join([f"• {role}" for role in created_roles]),
            color=0x00ff00
        )
        await interaction.followup.send(embed=embed, ephemeral=True)

    @app_commands.command(name="role_menu", description="Open the interactive role selection menu")
    async def role_menu(self, interaction: discord.Interaction):
        view = CategoryView()
        
        embed = discord.Embed(
            title="🎯 Role Selection Menu",
            description="**Select a category below to choose your roles!**\n\n✨ Features:\n• Multiple role selection\n• Real-time role updates\n• Easy category navigation\n• Visual role management",
            color=0x5865F2
        )
        embed.set_footer(text="Your roles will be updated automatically")
        
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

async def setup(bot):
    await bot.add_cog(ReactionRoles(bot))