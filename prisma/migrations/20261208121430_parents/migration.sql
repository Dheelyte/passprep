-- AlterEnum
ALTER TYPE "Role" ADD VALUE 'PARENT';

-- AlterTable
ALTER TABLE "payments" ADD COLUMN     "paid_by_id" TEXT;

-- AlterTable
ALTER TABLE "users" ADD COLUMN     "daily_goal" INTEGER;

-- CreateTable
CREATE TABLE "parent_links" (
    "id" TEXT NOT NULL,
    "parent_id" TEXT NOT NULL,
    "student_id" TEXT NOT NULL,
    "created_at" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "parent_links_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "parent_invites" (
    "id" TEXT NOT NULL,
    "token" TEXT NOT NULL,
    "code" TEXT NOT NULL,
    "from_role" "Role" NOT NULL,
    "parent_id" TEXT,
    "student_id" TEXT,
    "expires_at" TIMESTAMP(3) NOT NULL,
    "used_at" TIMESTAMP(3),
    "created_at" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "parent_invites_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "parent_messages" (
    "id" TEXT NOT NULL,
    "parent_id" TEXT NOT NULL,
    "student_id" TEXT NOT NULL,
    "body" TEXT NOT NULL,
    "read_at" TIMESTAMP(3),
    "created_at" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "parent_messages_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE INDEX "parent_links_student_id_idx" ON "parent_links"("student_id");

-- CreateIndex
CREATE UNIQUE INDEX "parent_links_parent_id_student_id_key" ON "parent_links"("parent_id", "student_id");

-- CreateIndex
CREATE UNIQUE INDEX "parent_invites_token_key" ON "parent_invites"("token");

-- CreateIndex
CREATE UNIQUE INDEX "parent_invites_code_key" ON "parent_invites"("code");

-- CreateIndex
CREATE INDEX "parent_invites_parent_id_idx" ON "parent_invites"("parent_id");

-- CreateIndex
CREATE INDEX "parent_invites_student_id_idx" ON "parent_invites"("student_id");

-- CreateIndex
CREATE INDEX "parent_messages_student_id_read_at_idx" ON "parent_messages"("student_id", "read_at");

-- CreateIndex
CREATE INDEX "parent_messages_parent_id_student_id_created_at_idx" ON "parent_messages"("parent_id", "student_id", "created_at");

-- AddForeignKey
ALTER TABLE "payments" ADD CONSTRAINT "payments_paid_by_id_fkey" FOREIGN KEY ("paid_by_id") REFERENCES "users"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_links" ADD CONSTRAINT "parent_links_parent_id_fkey" FOREIGN KEY ("parent_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_links" ADD CONSTRAINT "parent_links_student_id_fkey" FOREIGN KEY ("student_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_invites" ADD CONSTRAINT "parent_invites_parent_id_fkey" FOREIGN KEY ("parent_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_invites" ADD CONSTRAINT "parent_invites_student_id_fkey" FOREIGN KEY ("student_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_messages" ADD CONSTRAINT "parent_messages_parent_id_fkey" FOREIGN KEY ("parent_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "parent_messages" ADD CONSTRAINT "parent_messages_student_id_fkey" FOREIGN KEY ("student_id") REFERENCES "users"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- An invite comes from exactly one side.
ALTER TABLE "parent_invites" ADD CONSTRAINT "parent_invites_one_sender" CHECK (("parent_id" IS NULL) <> ("student_id" IS NULL));
