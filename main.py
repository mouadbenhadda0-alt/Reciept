import discord
from discord import app_commands
from discord.ui import View, Select, Modal, TextInput
from PIL import Image, ImageDraw, ImageFont
import io
import os
import random
import string
from datetime import datetime
from config import DISCORD_TOKEN, HANDLER

intents = discord.Intents.default()
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

# ========== TEMPLATE-ZEICHENFUNKTIONEN ==========

def draw_apple_receipt(produkt, name, adresse, email, bestellnr):
    img = Image.new("RGB", (600, 800), "white")
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("arial.ttf", 24)
        font_mid = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big
        font_small = font_big

    # Apple-Header
    draw.text((200, 20), "Apple", fill="#333333", font=font_big)
    draw.text((180, 55), "Bestellbestätigung", fill="#666666", font=font_mid)
    draw.line((50, 85, 550, 85), fill="#cccccc", width=2)

    y = 110
    draw.text((50, y), f"Bestellnummer: {bestellnr}", fill="#333", font=font_mid)
    draw.text((50, y+30), f"Datum: {datetime.now().strftime('%d.%m.%Y %H:%M')}", fill="#666", font=font_small)
    draw.line((50, y+60, 550, y+60), fill="#eee", width=1)

    y += 80
    draw.text((50, y), "PRODUKT", fill="#888", font=font_small)
    draw.text((50, y+25), produkt, fill="#000", font=font_mid)
    draw.text((450, y+25), "€ 1.199,00", fill="#000", font=font_mid)
    draw.line((50, y+55, 550, y+55), fill="#eee", width=1)

    y += 75
    draw.text((50, y), "LIEFERADRESSE", fill="#888", font=font_small)
    draw.text((50, y+25), name, fill="#000", font=font_small)
    draw.text((50, y+45), adresse, fill="#000", font=font_small)
    draw.line((50, y+70, 550, y+70), fill="#eee", width=1)

    y += 90
    draw.text((50, y), "E-MAIL", fill="#888", font=font_small)
    draw.text((50, y+25), email, fill="#007AFF", font=font_small)
    draw.line((50, y+55, 550, y+55), fill="#eee", width=1)

    y += 75
    draw.text((50, y), "ZAHLUNGSART", fill="#888", font=font_small)
    draw.text((50, y+25), "Visa **** 4242", fill="#000", font=font_small)

    draw.line((50, 750, 550, 750), fill="#ccc", width=2)
    draw.text((150, 760), "Vielen Dank für Ihre Bestellung!", fill="#666", font=font_small)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf

def draw_samsung_receipt(produkt, name, adresse, email, bestellnr):
    img = Image.new("RGB", (600, 800), "#1428A0")
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("arial.ttf", 24)
        font_mid = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big
        font_small = font_big

    draw.text((200, 20), "SAMSUNG", fill="white", font=font_big)
    draw.text((160, 55), "Order Confirmation", fill="white", font=font_mid)
    draw.line((50, 85, 550, 85), fill="white", width=2)

    y = 110
    draw.text((50, y), f"Order: {bestellnr}", fill="white", font=font_mid)
    draw.text((50, y+30), f"Date: {datetime.now().strftime('%d.%m.%Y')}", fill="#ccc", font=font_small)
    draw.line((50, y+60, 550, y+60), fill="white", width=1)

    y += 80
    draw.text((50, y), "PRODUCT", fill="#ccc", font=font_small)
    draw.text((50, y+25), produkt, fill="white", font=font_mid)
    draw.text((400, y+25), "€ 899,00", fill="white", font=font_mid)
    draw.line((50, y+55, 550, y+55), fill="white", width=1)

    y += 75
    draw.text((50, y), "SHIPPING TO", fill="#ccc", font=font_small)
    draw.text((50, y+25), name, fill="white", font=font_small)
    draw.text((50, y+45), adresse, fill="white", font=font_small)
    draw.line((50, y+70, 550, y+70), fill="white", width=1)

    y += 90
    draw.text((50, y), "EMAIL", fill="#ccc", font=font_small)
    draw.text((50, y+25), email, fill="#4FC3F7", font=font_small)
    draw.line((50, y+55, 550, y+55), fill="white", width=1)

    y += 75
    draw.text((50, y), "PAYMENT", fill="#ccc", font=font_small)
    draw.text((50, y+25), "Credit Card **** 1234", fill="white", font=font_small)

    draw.line((50, 750, 550, 750), fill="white", width=2)
    draw.text((160, 760), "Thank you for your order!", fill="white", font=font_small)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf

def draw_mediamarkt_receipt(produkt, name, adresse, email, bestellnr):
    img = Image.new("RGB", (600, 800), "#FFD700")
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("arial.ttf", 24)
        font_mid = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big
        font_small = font_big

    draw.text((140, 20), "MediaMarkt", fill="#D32F2F", font=font_big)
    draw.text((140, 55), "Bestellbestätigung", fill="#333", font=font_mid)
    draw.line((50, 85, 550, 85), fill="#D32F2F", width=2)

    y = 110
    draw.text((50, y), f"Bestell-Nr: {bestellnr}", fill="#333", font=font_mid)
    draw.text((50, y+30), f"Datum: {datetime.now().strftime('%d.%m.%Y %H:%M')}", fill="#666", font=font_small)
    draw.line((50, y+60, 550, y+60), fill="#333", width=1)

    y += 80
    draw.text((50, y), "ARTIKEL", fill="#333", font=font_small)
    draw.text((50, y+25), produkt, fill="#000", font=font_mid)
    draw.text((400, y+25), "€ 799,00", fill="#000", font=font_mid)
    draw.line((50, y+55, 550, y+55), fill="#333", width=1)

    y += 75
    draw.text((50, y), "LIEFERANSCHRIFT", fill="#333", font=font_small)
    draw.text((50, y+25), name, fill="#000", font=font_small)
    draw.text((50, y+45), adresse, fill="#000", font=font_small)
    draw.line((50, y+70, 550, y+70), fill="#333", width=1)

    y += 90
    draw.text((50, y), "E-MAIL", fill="#333", font=font_small)
    draw.text((50, y+25), email, fill="#1565C0", font=font_small)
    draw.line((50, y+55, 550, y+55), fill="#333", width=1)

    y += 75
    draw.text((50, y), "ZAHLUNG", fill="#333", font=font_small)
    draw.text((50, y+25), "PayPal", fill="#000", font=font_small)

    draw.line((50, 750, 550, 750), fill="#D32F2F", width=2)
    draw.text((150, 760), "Danke für deinen Einkauf!", fill="#333", font=font_small)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf

def draw_mcdonalds_receipt(produkt, bestellnr):
    img = Image.new("RGB", (400, 600), "#DA291C")
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("arial.ttf", 30)
        font_mid = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big
        font_small = font_big

    draw.text((120, 20), "McDonald's", fill="white", font=font_big)
    draw.text((100, 55), "BESTELLBON", fill="white", font=font_mid)
    draw.line((30, 85, 370, 85), fill="white", width=2)

    y = 110
    draw.text((30, y), f"Bestell-Nr: {bestellnr}", fill="white", font=font_mid)
    draw.text((30, y+30), f"Datum: {datetime.now().strftime('%d.%m.%Y %H:%M')}", fill="#FFCCCB", font=font_small)
    draw.line((30, y+65, 370, y+65), fill="white", width=1)

    y += 85
    draw.text((30, y), "PRODUKT", fill="#FFCCCB", font=font_small)
    draw.text((30, y+25), produkt, fill="white", font=font_mid)
    draw.text((300, y+25), "€ 8,99", fill="white", font=font_mid)

    y += 65
    draw.line((30, y, 370, y), fill="white", width=1)
    y += 10
    draw.text((30, y), "MwSt 19%", fill="#FFCCCB", font=font_small)
    draw.text((300, y), "€ 1,43", fill="white", font=font_small)
    y += 20
    draw.text((30, y), "GESAMT", fill="white", font=font_mid)
    draw.text((300, y), "€ 8,99", fill="white", font=font_mid)

    draw.line((30, 520, 370, 520), fill="white", width=2)
    draw.text((100, 530), "Guten Appetit!", fill="white", font=font_mid)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf

# ========== MODAL (Eingabe-Formular) ==========

class ReceiptModal(Modal):
    def __init__(self, handler_key):
        super().__init__(title=f"{HANDLER[handler_key]} - Eingabe")
        self.handler_key = handler_key

        self.add_item(TextInput(label="Produkt/Artikel", placeholder="z.B. iPhone 15 Pro Max 256GB"))
        self.add_item(TextInput(label="Name", placeholder="Max Mustermann"))
        self.add_item(TextInput(label="Adresse", placeholder="Musterstr. 1, 12345 Berlin"))
        self.add_item(TextInput(label="E-Mail", placeholder="max@email.de"))

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        produkt = self.children[0].value
        name = self.children[1].value
        adresse = self.children[2].value
        email = self.children[3].value
        bestellnr = random_order_id()

        if self.handler_key == "apple":
            buf = draw_apple_receipt(produkt, name, adresse, email, bestellnr)
        elif self.handler_key == "samsung":
            buf = draw_samsung_receipt(produkt, name, adresse, email, bestellnr)
        elif self.handler_key == "mediamarkt":
            buf = draw_mediamarkt_receipt(produkt, name, adresse, email, bestellnr)
        elif self.handler_key == "mcdonalds":
            buf = draw_mcdonalds_receipt(produkt, bestellnr)
        else:
            await interaction.followup.send("❌ Unbekannter Händler")
            return

        file = discord.File(buf, filename="bon.png")
        embed = discord.Embed(
            title=f"✅ {HANDLER[self.handler_key]}",
            description=f"**Produkt:** {produkt}\n**Bestellnummer:** {bestellnr}\n**Name:** {name}\n**Adresse:** {adresse}\n**E-Mail:** {email}",
            color=0x00ff00 if self.handler_key != "mcdonalds" else 0xDA291C
        )
        embed.set_image(url="attachment://bon.png")
        await interaction.followup.send(embed=embed, file=file)

class McDoModal(Modal):
    def __init__(self):
        super().__init__(title="McDonald's - Eingabe")
        self.add_item(TextInput(label="Produkte", placeholder="z.B. Big Mac, Pommes, Cola"))
        self.add_item(TextInput(label="Bestellnummer (oder leer)", required=False, placeholder="optional"))

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        produkt = self.children[0].value
        bestellnr = self.children[1].value or random_order_id()
        buf = draw_mcdonalds_receipt(produkt, bestellnr)

        file = discord.File(buf, filename="bon.png")
        embed = discord.Embed(
            title="🍔 McDonald's (Kassenbon)",
            description=f"**Produkte:** {produkt}\n**Bestellnummer:** {bestellnr}",
            color=0xDA291C
        )
        embed.set_image(url="attachment://bon.png")
        await interaction.followup.send(embed=embed, file=file)

def random_order_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

# ========== SELECT MENU ==========

class HandlerSelect(View):
    def __init__(self):
        super().__init__(timeout=120)
        select = Select(
            placeholder="Wähle einen Händler aus...",
            options=[
                discord.SelectOption(label="Apple (Email-Bon)", value="apple", emoji="🍎"),
                discord.SelectOption(label="Samsung (Email-Bon)", value="samsung", emoji="📱"),
                discord.SelectOption(label="Media Markt DE (Email-Bon)", value="mediamarkt", emoji="🛒"),
                discord.SelectOption(label="McDonald's (Kassenbon)", value="mcdonalds", emoji="🍔"),
            ]
        )
        select.callback = self.select_callback
        self.add_item(select)

    async def select_callback(self, interaction: discord.Interaction):
        choice = interaction.data["values"][0]
        if choice == "mcdonalds":
            await interaction.response.send_modal(McDoModal())
        else:
            await interaction.response.send_modal(ReceiptModal(choice))

# ========== SLASH COMMAND ==========

@tree.command(name="bon", description="Generiere einen Kassenbon / Email-Bon")
async def bon_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "📋 **Wähle einen Händler aus:**",
        view=HandlerSelect()
    )

@tree.command(name="hilfe", description="Zeigt die Hilfe an")
async def hilfe_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📄 Receipt Generator Bot",
        description="**Commands:**\n`/bon` – Händler auswählen und Bon generieren\n`/hilfe` – Diese Hilfe\n\n**Verfügbare Händler:**\n🍎 Apple (Email-Bon)\n📱 Samsung (Email-Bon)\n🛒 Media Markt DE (Email-Bon)\n🍔 McDonald's (Kassenbon)",
        color=0x00ff00
    )
    await interaction.response.send_message(embed=embed)

# ========== BOT START ==========

@bot.event
async def on_ready():
    await tree.sync()
    print(f"✅ Bot online als {bot.user}")

if __name__ == "__main__":
    bot.run(DISCORD_TOKEN)
