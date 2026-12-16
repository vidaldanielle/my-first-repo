import { test, expect } from '@playwright/test';

test.describe('Policy search', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('shows matching policies for a keyword', async ({ page }) => {
    const searchBox = page.getByRole('textbox', { name: 'Hanapin ang polisiya' });

    await searchBox.fill('leave');

    await expect(
      page.getByRole('heading', { name: 'Remote Work Policy' })
    ).toHaveCount(0);

    await expect(
      page.getByRole('heading', { name: 'Annual Leave Policy' })
    ).toBeVisible();
    await expect(
      page.getByRole('heading', { name: 'Sick Leave Policy' })
    ).toBeVisible();
  });

  test('shows a message when nothing matches', async ({ page }) => {
    const searchBox = page.getByRole('textbox', { name: 'Hanapin ang polisiya' });

    await searchBox.fill('xyz');

    await expect(page.getByText('Walang nahanap na polisiya.')).toBeVisible();
    await expect(page.getByRole('listitem')).toHaveCount(0);
  });
});