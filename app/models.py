from sqlalchemy import Column, Integer, String, ForeignKey, Date

from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String)
    invoices = relationship("Invoice", back_populates="client")


class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    date = Column(Date)
    status = Column(String, default="draft")
    client = relationship("Client", back_populates="invoices")
    line_items = relationship("LineItem", back_populates="invoice")


class LineItem(Base):
    __tablename__ = "line_items"
    id = Column(Integer, primary_key=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"))
    description = Column(String)
    quantity = Column(Integer, default=1)
    unit_price = Column(Integer)  # cents
    invoice = relationship("Invoice", back_populates="line_items")
